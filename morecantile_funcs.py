"""مولّد تلقائياً — مكتبة morecantile لـ APL.

مكتبة morecantile للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية morecantile، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MORECANTILE_FUNCS = {
    "موريكانتيل_ديفاولتس_تيل_ماتريكس_سيتس": "morecantile.defaults.TileMatrixSets",
    "موريكانتيل_ديفاولتس_تيل_ماتريكس_سيتس_جلب": "morecantile.defaults.TileMatrixSets.get",
    "موريكانتيل_ديفاولتس_تيل_ماتريكس_سيتس_ريجيستير": "morecantile.defaults.TileMatrixSets.register",
    "موريكانتيل_ديفاولتس_تيل_ماتريكس_سيتس_قائمة": "morecantile.defaults.TileMatrixSets.list",
    "موريكانتيل_سكريبتس_كلي_تكرار_أسطر": "morecantile.scripts.cli.iter_lines",
    "موريكانتيل_سكريبتس_كلي_كوردس": "morecantile.scripts.cli.coords",
    "موريكانتيل_سكريبتس_كلي_كونفيجور_تسجيل": "morecantile.scripts.cli.configure_logging",
    "موريكانتيل_سكريبتس_كلي_نورماليز_ساورك": "morecantile.scripts.cli.normalize_source",
    "موريكانتيل_سكريبتس_كلي_نورماليز_ينبوت": "morecantile.scripts.cli.normalize_input",
    "موريكانتيل_كومونس_باوندينج_بوكس": "morecantile.commons.BoundingBox",
    "موريكانتيل_كومونس_تيل": "morecantile.commons.Tile",
    "موريكانتيل_كومونس_كوردس": "morecantile.commons.Coords",
    "موريكانتيل_موديلس_CRS": "morecantile.models.CRS",
    "موريكانتيل_موديلس_CRS_إلى_بروج_4": "morecantile.models.CRS.to_proj4",
    "موريكانتيل_موديلس_CRS_إلى_جسون": "morecantile.models.CRS.to_json",
    "موريكانتيل_موديلس_CRS_إلى_قاموس": "morecantile.models.CRS.to_dict",
    "موريكانتيل_موديلس_CRS_إلى_وري": "morecantile.models.CRS_to_uri",
    "موريكانتيل_موديلس_CRS_إلى_وكت": "morecantile.models.CRS.to_wkt",
    "موريكانتيل_موديلس_CRS_إلى_يبسج": "morecantile.models.CRS.to_epsg",
    "موريكانتيل_موديلس_CRS_ريف": "morecantile.models.CRSRef",
    "موريكانتيل_موديلس_CRS_موديل_بوست_ينيت": "morecantile.models.CRS.model_post_init",
    "موريكانتيل_موديلس_CRS_وري": "morecantile.models.CRSUri",
    "موريكانتيل_موديلس_TMS_باوندينج_بوكس": "morecantile.models.TMSBoundingBox",
    "موريكانتيل_موديلس_تيل_ماتريكس": "morecantile.models.TileMatrix",
    "موريكانتيل_موديلس_تيل_ماتريكس_جلب_كوليسك_عامل": "morecantile.models.TileMatrix.get_coalesce_factor",
    "موريكانتيل_موديلس_تيل_ماتريكس_ضبط": "morecantile.models.TileMatrixSet",
    "موريكانتيل_موديلس_تيل_ماتريكس_ضبط_بارينت": "morecantile.models.TileMatrixSet.parent",
    "موريكانتيل_موديلس_تيل_ماتريكس_ضبط_باوندس": "morecantile.models.TileMatrixSet.bounds",
    "موريكانتيل_موديلس_تيل_ماتريكس_ضبط_تشيك_فور_ولد_سبيسيفيكاتيون": "morecantile.models.TileMatrixSet.check_for_old_specification",
    "موريكانتيل_موديلس_تيل_ماتريكس_ضبط_تشيلدرين": "morecantile.models.TileMatrixSet.children",
    "موريكانتيل_موديلس_تيل_ماتريكس_ضبط_تيل": "morecantile.models.TileMatrixSet.tile",
    "موريكانتيل_موديلس_تيل_ماتريكس_ضبط_تيليس": "morecantile.models.TileMatrixSet.tiles",
    "موريكانتيل_موديلس_تيل_ماتريكس_ضبط_راستيريو_كرس": "morecantile.models.TileMatrixSet.rasterio_crs",
    "موريكانتيل_موديلس_تيل_ماتريكس_ضبط_رتّب_تيل_ماتريسيس": "morecantile.models.TileMatrixSet.sort_tile_matrices",
    "موريكانتيل_موديلس_تيل_ماتريكس_ضبط_زوم_فور_ريس": "morecantile.models.TileMatrixSet.zoom_for_res",
    "موريكانتيل_موديلس_تيل_ماتريكس_ضبط_ضبط_جيوجرافيك_كرس": "morecantile.models.TileMatrixSet.set_geographic_crs",
    "موريكانتيل_موديلس_تيل_ماتريكس_ضبط_فروم_ف_1": "morecantile.models.TileMatrixSet.from_v1",
    "موريكانتيل_موديلس_تيل_ماتريكس_ضبط_فيتور": "morecantile.models.TileMatrixSet.feature",
    "موريكانتيل_موديلس_تيل_ماتريكس_ضبط_كسي": "morecantile.models.TileMatrixSet.xy",
    "موريكانتيل_موديلس_تيل_ماتريكس_ضبط_كسي_باوندس": "morecantile.models.TileMatrixSet.xy_bounds",
    "موريكانتيل_موديلس_تيل_ماتريكس_ضبط_كسي_بوكس": "morecantile.models.TileMatrixSet.xy_bbox",
    "موريكانتيل_موديلس_تيل_ماتريكس_ضبط_كوادكي": "morecantile.models.TileMatrixSet.quadkey",
    "موريكانتيل_موديلس_تيل_ماتريكس_ضبط_كوادكي_إلى_تيل": "morecantile.models.TileMatrixSet.quadkey_to_tile",
    "موريكانتيل_موديلس_تيل_ماتريكس_ضبط_كوستوم": "morecantile.models.TileMatrixSet.custom",
    "موريكانتيل_موديلس_تيل_ماتريكس_ضبط_لر": "morecantile.models.TileMatrixSet.lr",
    "موريكانتيل_موديلس_تيل_ماتريكس_ضبط_لنجلات": "morecantile.models.TileMatrixSet.lnglat",
    "موريكانتيل_موديلس_تيل_ماتريكس_ضبط_ماتريكس": "morecantile.models.TileMatrixSet.matrix",
    "موريكانتيل_موديلس_تيل_ماتريكس_ضبط_ماتريكس_إلى_جيوجسون": "morecantile.models.TileMatrixSet.matrix_to_geojson",
    "موريكانتيل_موديلس_تيل_ماتريكس_ضبط_موديل_بوست_ينيت": "morecantile.models.TileMatrixSet.model_post_init",
    "موريكانتيل_موديلس_تيل_ماتريكس_ضبط_مينماكس": "morecantile.models.TileMatrixSet.minmax",
    "موريكانتيل_موديلس_تيل_ماتريكس_ضبط_نيغبورس": "morecantile.models.TileMatrixSet.neighbors",
    "موريكانتيل_موديلس_تيل_ماتريكس_ضبط_هل_فاريابل": "morecantile.models.TileMatrixSet.is_variable",
    "موريكانتيل_موديلس_تيل_ماتريكس_ضبط_هل_فاليد": "morecantile.models.TileMatrixSet.is_valid",
    "موريكانتيل_موديلس_تيل_ماتريكس_ضبط_هل_كوادتري": "morecantile.models.TileMatrixSet.is_quadtree",
    "موريكانتيل_موديلس_تيل_ماتريكس_ضبط_ول": "morecantile.models.TileMatrixSet.ul",
    "موريكانتيل_موديلس_تيل_ماتريكس_ضبط_ينتيرسيكت_تمس": "morecantile.models.TileMatrixSet.intersect_tms",
    "موريكانتيل_موديلس_روت_موديل_اتحاد_نص_CRS_وري_كرسوكت_CRS_ريف": "morecantile.models.RootModel[Union[str, CRSUri, CRSWKT, CRSRef]]",
    "موريكانتيل_موديلس_فاريابل_ماتريكس_ويدث": "morecantile.models.variableMatrixWidth",
    "موريكانتيل_موديلس_كرس_اكسيس_ينفيرتيد": "morecantile.models.crs_axis_inverted",
    "موريكانتيل_موديلس_كرسوكت": "morecantile.models.CRSWKT",
    "موريكانتيل_موديلس_ورديريد_اكسيس_ينفيرتيد": "morecantile.models.ordered_axis_inverted",
    "موريكانتيل_وتيلس_إلى_راستيريو_كرس": "morecantile.utils.to_rasterio_crs",
    "موريكانتيل_وتيلس_بوكس_إلى_فيتور": "morecantile.utils.bbox_to_feature",
    "موريكانتيل_وتيلس_بوينت_ين_بوكس": "morecantile.utils.point_in_bbox",
    "موريكانتيل_وتيلس_ترونكات_كورديناتيس": "morecantile.utils.truncate_coordinates",
    "موريكانتيل_وتيلس_تشيك_كوادكي_سوبورت": "morecantile.utils.check_quadkey_support",
    "موريكانتيل_وتيلس_لونس_يحتوي_انتيميريديان": "morecantile.utils.lons_contain_antimeridian",
    "موريكانتيل_وتيلس_ميتيرس_بير_ونيت": "morecantile.utils.meters_per_unit",
    "موريكانتيل_وتيلس_هل_بوير_من_تو": "morecantile.utils.is_power_of_two",
    "موريكانتيل_يرورس_بوينت_اوتسيد_TMS_باوندس": "morecantile.errors.PointOutsideTMSBounds",
    "موريكانتيل_يرورس_تيل_ارج_بارسينج_خطأ": "morecantile.errors.TileArgParsingError",
    "موريكانتيل_يرورس_ديبريكاتيون_خطأ": "morecantile.errors.DeprecationError",
    "موريكانتيل_يرورس_كواد_مفتاح_خطأ": "morecantile.errors.QuadKeyError",
    "موريكانتيل_يرورس_موريكانتيل_خطأ": "morecantile.errors.MorecantileError",
    "موريكانتيل_يرورس_نو_كوادكي_سوبورت": "morecantile.errors.NoQuadkeySupport",
    "موريكانتيل_يرورس_ينفاليد_زوم_خطأ": "morecantile.errors.InvalidZoomError",
    "موريكانتيل_يرورس_ينفاليد_لاتيتود_خطأ": "morecantile.errors.InvalidLatitudeError",
    "موريكانتيل_يرورس_ينفاليد_يدينتيفير": "morecantile.errors.InvalidIdentifier",
}

MORECANTILE_CONSTS = {
    "موريكانتيل_موديلس_LL_يبسيلون": "morecantile.models.LL_EPSILON",
}

IMPORT_MODULES = ['morecantile', 'morecantile.commons', 'morecantile.defaults', 'morecantile.errors', 'morecantile.models', 'morecantile.scripts.cli', 'morecantile.utils']
IMPORT_CHECK = r"(?<![\w.])(?:morecantile)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MORECANTILE_HELP = [
    "# morecantile - مكتبة morecantile للغة APL",
]

_MORECANTILE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _morecantile_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MORECANTILE_CONSTS:
        return MORECANTILE_CONSTS[word]
    if word in MORECANTILE_FUNCS:
        return MORECANTILE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MORECANTILE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MORECANTILE_TOKEN.sub(_morecantile_replace, text)
