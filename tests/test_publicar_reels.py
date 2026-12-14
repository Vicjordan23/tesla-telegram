import json
import sys
import tempfile
import unittest
from datetime import datetime
from unittest import mock
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import publicar_reels as r

ENTRADA = {"id": "v1", "desde": "2026-12-01 19:30", "video": "reels/v1.mp4",
           "facebook": "texto fb", "instagram": "texto ig"}


class Meta:
    """Doble de la API de Meta: apunta cada llamada y puede fallar en un paso concreto."""

    def __init__(self, falla=None):
        self.falla, self.llamadas = falla, []

    def __call__(self, url, token, datos=None, cabeceras=None, cuerpo=None):
        paso = self.paso(url, datos, cuerpo)
        self.llamadas.append(paso)
        if paso == self.falla:
            raise r.Fallo("fallo simulado en " + paso)
        return {"fb_inicio": {"video_id": "F1", "upload_url": "https://rupload.facebook.com/video-upload/v21.0/F1"},
                "fb_subida": {"success": True},
                "fb_publicar": {"success": True},
                "ig_usuario": {"instagram_business_account": {"id": "U1"}},
                "ig_contenedor": {"id": "C1", "uri": "https://rupload.facebook.com/ig-api-upload/v21.0/C1"},
                "ig_subida": {"success": True},
                "ig_estado": {"status_code": "FINISHED"},
                "ig_publicar": {"id": "M1"}}[paso]

    @staticmethod
    def paso(url, datos, cuerpo):
        if "rupload" in url:
            return "ig_subida" if "ig-api-upload" in url else "fb_subida"
        if url.endswith("/video_reels"):
            return "fb_inicio" if datos["upload_phase"] == "start" else "fb_publicar"
        if "instagram_business_account" in url:
            return "ig_usuario"
        if "/media?" in url or url.endswith("/media"):
            return "ig_contenedor"
        if url.endswith("/media_publish"):
            return "ig_publicar"
        return "ig_estado"


class Pruebas(unittest.TestCase):
    def publicar(self, meta, estado=None, guardar=None):
        estado = {} if estado is None else estado
        copias = []
        ok = r.procesar(ENTRADA, b"video", "TOKEN", estado,
                        guardar or (lambda e: copias.append(json.loads(json.dumps(e)))),
                        meta, lambda s: None)
        return ok, estado, copias

    def test_publica_en_las_dos_redes_y_marca_antes_de_publicar(self):
        meta = Meta()
        ok, estado, copias = self.publicar(meta)
        self.assertTrue(ok)
        self.assertEqual(estado["v1"]["facebook"]["estado"], "publicado")
        self.assertEqual(estado["v1"]["instagram"]["id"], "M1")
        self.assertEqual(copias[0]["v1"]["facebook"]["estado"], "revisar")

    def test_no_repite_lo_ya_publicado_ni_lo_que_hay_que_revisar(self):
        meta = Meta()
        self.publicar(meta, {"v1": {"facebook": {"estado": "publicado"}, "instagram": {"estado": "revisar"}}})
        self.assertEqual(meta.llamadas, [])

    def test_fallo_al_subir_se_puede_reintentar_y_no_frena_la_otra_red(self):
        ok, estado, _ = self.publicar(Meta("fb_subida"))
        self.assertFalse(ok)
        self.assertNotIn("facebook", estado["v1"])
        self.assertEqual(estado["v1"]["instagram"]["estado"], "publicado")

    def test_fallo_al_publicar_queda_para_revisar(self):
        ok, estado, _ = self.publicar(Meta("ig_publicar"))
        self.assertFalse(ok)
        self.assertEqual(estado["v1"]["instagram"]["estado"], "revisar")

    def test_si_no_se_puede_guardar_el_estado_no_se_publica(self):
        meta = Meta()

        def guardar(_):
            raise r.Fallo("sin push")

        ok, estado, _ = self.publicar(meta, guardar=guardar)
        self.assertFalse(ok)
        self.assertNotIn("fb_publicar", meta.llamadas)
        self.assertNotIn("ig_publicar", meta.llamadas)

    def test_solo_toca_dentro_de_las_24_horas(self):
        toca = lambda hora: r.pendiente([ENTRADA], {}, datetime.strptime(hora, r.FORMATO))
        self.assertIsNone(toca("2026-12-01 19:29"))
        self.assertEqual(toca("2026-12-01 19:30"), ENTRADA)
        self.assertIsNone(toca("2026-12-02 19:31"))

    def test_anadir_copia_el_video_y_limpia_el_texto(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            (d / "x_musica.mp4").write_bytes(b"v")
            (d / "x.txt").write_text("## Instagram\nTITULO: t\nlinea ig\nENLACE: https://a\n\n"
                                     "## Facebook\nTITULO: t\nlinea fb\nENLACE: https://b\n", encoding="utf-8")
            e = r.anadir(d / "x_musica.mp4", d / "x.txt", "2026-12-01 19:30", d)
            self.assertEqual((e["id"], e["instagram"], e["facebook"]), ("x", "linea ig", "linea fb"))
            self.assertTrue((d / e["video"]).exists())
            with self.assertRaises(r.Fallo):
                r.anadir(d / "x_musica.mp4", d / "x.txt", "2026-12-02 19:30", d)


class Comentario(unittest.TestCase):
    TEXTO = "Web: https://chollesla.es/chollo/x?utm_source=facebook&utm_medium=social&utm_campaign=real-x\nfin"

    def publicar(self, falla_comentario=False, hoy=datetime(2026, 12, 13)):
        meta, mensajes, estado = Meta(), [], {}

        def llamar(url, token, datos=None, cabeceras=None, cuerpo=None):
            if url.endswith("/comments"):
                mensajes.append(datos["message"])
                if falla_comentario:
                    raise r.Fallo("sin permiso")
                return {"id": "K1"}
            return meta(url, token, datos, cabeceras, cuerpo)

        with mock.patch.object(r, "ahora_madrid", lambda: hoy):
            ok = r.procesar(dict(ENTRADA, facebook=self.TEXTO, instagram=""), b"v", "T", estado, lambda e: None, llamar, lambda s: None)
        return ok, mensajes, estado["v1"]["facebook"]

    def test_comenta_con_la_campana_marcada(self):
        ok, mensajes, hecho = self.publicar()
        self.assertEqual((ok, hecho["comentario"], len(mensajes)), (True, "ok", 1))
        self.assertIn("utm_campaign=comentario.real-x", mensajes[0])

    def test_si_falla_el_comentario_la_publicacion_sigue_bien(self):
        ok, mensajes, hecho = self.publicar(falla_comentario=True)
        self.assertEqual((ok, hecho["estado"]), (True, "publicado"))
        self.assertTrue(hecho["comentario"].startswith("error"))

    def test_sigue_comentando_despues_de_la_prueba(self):
        self.assertTrue(self.publicar(hoy=datetime(2026, 12, 20))[1])

    def test_con_fecha_de_fin_pasada_no_comenta(self):
        with mock.patch.object(r, "COMENTAR_HASTA", "2026-12-19"):
            self.assertEqual(self.publicar(hoy=datetime(2026, 12, 20))[1], [])


if __name__ == "__main__":
    unittest.main()
