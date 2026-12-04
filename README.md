# مكتبة morecantile للغة APL

مكتبة morecantile للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `morecantile`.

## التثبيت

```
عمار مكتبة تحميل morecantile
```

أو من داخل مشروعك:

```apl
استورد morecantile
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `morecantile`، فلازم تكون متسطبة:

```
pip install morecantile
```

## الكلمات اللي بتضيفها

**79 عنصراً عربياً** (الدوال: 78، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `موريكانتيل_ديفاولتس_تيل_ماتريكس_سيتس` | `morecantile.defaults.TileMatrixSets` | دالة |
| `موريكانتيل_ديفاولتس_تيل_ماتريكس_سيتس_جلب` | `morecantile.defaults.TileMatrixSets.get` | دالة |
| `موريكانتيل_ديفاولتس_تيل_ماتريكس_سيتس_ريجيستير` | `morecantile.defaults.TileMatrixSets.register` | دالة |
| `موريكانتيل_ديفاولتس_تيل_ماتريكس_سيتس_قائمة` | `morecantile.defaults.TileMatrixSets.list` | دالة |
| `موريكانتيل_سكريبتس_كلي_تكرار_أسطر` | `morecantile.scripts.cli.iter_lines` | دالة |
| `موريكانتيل_سكريبتس_كلي_كوردس` | `morecantile.scripts.cli.coords` | دالة |
| `موريكانتيل_سكريبتس_كلي_كونفيجور_تسجيل` | `morecantile.scripts.cli.configure_logging` | دالة |
| `موريكانتيل_سكريبتس_كلي_نورماليز_ساورك` | `morecantile.scripts.cli.normalize_source` | دالة |
| `موريكانتيل_سكريبتس_كلي_نورماليز_ينبوت` | `morecantile.scripts.cli.normalize_input` | دالة |
| `موريكانتيل_كومونس_باوندينج_بوكس` | `morecantile.commons.BoundingBox` | دالة |
| `موريكانتيل_كومونس_تيل` | `morecantile.commons.Tile` | دالة |
| `موريكانتيل_كومونس_كوردس` | `morecantile.commons.Coords` | دالة |
| `موريكانتيل_موديلس_CRS` | `morecantile.models.CRS` | دالة |
| `موريكانتيل_موديلس_CRS_إلى_بروج_4` | `morecantile.models.CRS.to_proj4` | دالة |
| `موريكانتيل_موديلس_CRS_إلى_جسون` | `morecantile.models.CRS.to_json` | دالة |
| `موريكانتيل_موديلس_CRS_إلى_قاموس` | `morecantile.models.CRS.to_dict` | دالة |
| `موريكانتيل_موديلس_CRS_إلى_وري` | `morecantile.models.CRS_to_uri` | دالة |
| `موريكانتيل_موديلس_CRS_إلى_وكت` | `morecantile.models.CRS.to_wkt` | دالة |
| `موريكانتيل_موديلس_CRS_إلى_يبسج` | `morecantile.models.CRS.to_epsg` | دالة |
| `موريكانتيل_موديلس_CRS_ريف` | `morecantile.models.CRSRef` | دالة |
| `موريكانتيل_موديلس_CRS_موديل_بوست_ينيت` | `morecantile.models.CRS.model_post_init` | دالة |
| `موريكانتيل_موديلس_CRS_وري` | `morecantile.models.CRSUri` | دالة |
| `موريكانتيل_موديلس_TMS_باوندينج_بوكس` | `morecantile.models.TMSBoundingBox` | دالة |
| `موريكانتيل_موديلس_تيل_ماتريكس` | `morecantile.models.TileMatrix` | دالة |
| `موريكانتيل_موديلس_تيل_ماتريكس_جلب_كوليسك_عامل` | `morecantile.models.TileMatrix.get_coalesce_factor` | دالة |
| `موريكانتيل_موديلس_تيل_ماتريكس_ضبط` | `morecantile.models.TileMatrixSet` | دالة |
| `موريكانتيل_موديلس_تيل_ماتريكس_ضبط_بارينت` | `morecantile.models.TileMatrixSet.parent` | دالة |
| `موريكانتيل_موديلس_تيل_ماتريكس_ضبط_باوندس` | `morecantile.models.TileMatrixSet.bounds` | دالة |
| `موريكانتيل_موديلس_تيل_ماتريكس_ضبط_تشيك_فور_ولد_سبيسيفيكاتيون` | `morecantile.models.TileMatrixSet.check_for_old_specification` | دالة |
| `موريكانتيل_موديلس_تيل_ماتريكس_ضبط_تشيلدرين` | `morecantile.models.TileMatrixSet.children` | دالة |
| `موريكانتيل_موديلس_تيل_ماتريكس_ضبط_تيل` | `morecantile.models.TileMatrixSet.tile` | دالة |
| `موريكانتيل_موديلس_تيل_ماتريكس_ضبط_تيليس` | `morecantile.models.TileMatrixSet.tiles` | دالة |
| `موريكانتيل_موديلس_تيل_ماتريكس_ضبط_راستيريو_كرس` | `morecantile.models.TileMatrixSet.rasterio_crs` | دالة |
| `موريكانتيل_موديلس_تيل_ماتريكس_ضبط_رتّب_تيل_ماتريسيس` | `morecantile.models.TileMatrixSet.sort_tile_matrices` | دالة |
| `موريكانتيل_موديلس_تيل_ماتريكس_ضبط_زوم_فور_ريس` | `morecantile.models.TileMatrixSet.zoom_for_res` | دالة |
| `موريكانتيل_موديلس_تيل_ماتريكس_ضبط_ضبط_جيوجرافيك_كرس` | `morecantile.models.TileMatrixSet.set_geographic_crs` | دالة |
| `موريكانتيل_موديلس_تيل_ماتريكس_ضبط_فروم_ف_1` | `morecantile.models.TileMatrixSet.from_v1` | دالة |
| `موريكانتيل_موديلس_تيل_ماتريكس_ضبط_فيتور` | `morecantile.models.TileMatrixSet.feature` | دالة |
| `موريكانتيل_موديلس_تيل_ماتريكس_ضبط_كسي` | `morecantile.models.TileMatrixSet.xy` | دالة |
| `موريكانتيل_موديلس_تيل_ماتريكس_ضبط_كسي_باوندس` | `morecantile.models.TileMatrixSet.xy_bounds` | دالة |
| `موريكانتيل_موديلس_تيل_ماتريكس_ضبط_كسي_بوكس` | `morecantile.models.TileMatrixSet.xy_bbox` | دالة |
| `موريكانتيل_موديلس_تيل_ماتريكس_ضبط_كوادكي` | `morecantile.models.TileMatrixSet.quadkey` | دالة |
| `موريكانتيل_موديلس_تيل_ماتريكس_ضبط_كوادكي_إلى_تيل` | `morecantile.models.TileMatrixSet.quadkey_to_tile` | دالة |
| `موريكانتيل_موديلس_تيل_ماتريكس_ضبط_كوستوم` | `morecantile.models.TileMatrixSet.custom` | دالة |
| `موريكانتيل_موديلس_تيل_ماتريكس_ضبط_لر` | `morecantile.models.TileMatrixSet.lr` | دالة |
| `موريكانتيل_موديلس_تيل_ماتريكس_ضبط_لنجلات` | `morecantile.models.TileMatrixSet.lnglat` | دالة |
| `موريكانتيل_موديلس_تيل_ماتريكس_ضبط_ماتريكس` | `morecantile.models.TileMatrixSet.matrix` | دالة |
| `موريكانتيل_موديلس_تيل_ماتريكس_ضبط_ماتريكس_إلى_جيوجسون` | `morecantile.models.TileMatrixSet.matrix_to_geojson` | دالة |
| `موريكانتيل_موديلس_تيل_ماتريكس_ضبط_موديل_بوست_ينيت` | `morecantile.models.TileMatrixSet.model_post_init` | دالة |
| `موريكانتيل_موديلس_تيل_ماتريكس_ضبط_مينماكس` | `morecantile.models.TileMatrixSet.minmax` | دالة |
| `موريكانتيل_موديلس_تيل_ماتريكس_ضبط_نيغبورس` | `morecantile.models.TileMatrixSet.neighbors` | دالة |
| `موريكانتيل_موديلس_تيل_ماتريكس_ضبط_هل_فاريابل` | `morecantile.models.TileMatrixSet.is_variable` | دالة |
| `موريكانتيل_موديلس_تيل_ماتريكس_ضبط_هل_فاليد` | `morecantile.models.TileMatrixSet.is_valid` | دالة |
| `موريكانتيل_موديلس_تيل_ماتريكس_ضبط_هل_كوادتري` | `morecantile.models.TileMatrixSet.is_quadtree` | دالة |
| `موريكانتيل_موديلس_تيل_ماتريكس_ضبط_ول` | `morecantile.models.TileMatrixSet.ul` | دالة |
| `موريكانتيل_موديلس_تيل_ماتريكس_ضبط_ينتيرسيكت_تمس` | `morecantile.models.TileMatrixSet.intersect_tms` | دالة |
| `موريكانتيل_موديلس_روت_موديل_اتحاد_نص_CRS_وري_كرسوكت_CRS_ريف` | `morecantile.models.RootModel[Union[str, CRSUri, CRSWKT, CRSRef]]` | دالة |
| `موريكانتيل_موديلس_فاريابل_ماتريكس_ويدث` | `morecantile.models.variableMatrixWidth` | دالة |
| `موريكانتيل_موديلس_كرس_اكسيس_ينفيرتيد` | `morecantile.models.crs_axis_inverted` | دالة |
| `موريكانتيل_موديلس_كرسوكت` | `morecantile.models.CRSWKT` | دالة |
| `موريكانتيل_موديلس_ورديريد_اكسيس_ينفيرتيد` | `morecantile.models.ordered_axis_inverted` | دالة |
| `موريكانتيل_وتيلس_إلى_راستيريو_كرس` | `morecantile.utils.to_rasterio_crs` | دالة |
| `موريكانتيل_وتيلس_بوكس_إلى_فيتور` | `morecantile.utils.bbox_to_feature` | دالة |
| `موريكانتيل_وتيلس_بوينت_ين_بوكس` | `morecantile.utils.point_in_bbox` | دالة |
| `موريكانتيل_وتيلس_ترونكات_كورديناتيس` | `morecantile.utils.truncate_coordinates` | دالة |
| `موريكانتيل_وتيلس_تشيك_كوادكي_سوبورت` | `morecantile.utils.check_quadkey_support` | دالة |
| `موريكانتيل_وتيلس_لونس_يحتوي_انتيميريديان` | `morecantile.utils.lons_contain_antimeridian` | دالة |
| `موريكانتيل_وتيلس_ميتيرس_بير_ونيت` | `morecantile.utils.meters_per_unit` | دالة |
| `موريكانتيل_وتيلس_هل_بوير_من_تو` | `morecantile.utils.is_power_of_two` | دالة |
| `موريكانتيل_يرورس_بوينت_اوتسيد_TMS_باوندس` | `morecantile.errors.PointOutsideTMSBounds` | دالة |
| `موريكانتيل_يرورس_تيل_ارج_بارسينج_خطأ` | `morecantile.errors.TileArgParsingError` | دالة |
| `موريكانتيل_يرورس_ديبريكاتيون_خطأ` | `morecantile.errors.DeprecationError` | دالة |
| `موريكانتيل_يرورس_كواد_مفتاح_خطأ` | `morecantile.errors.QuadKeyError` | دالة |
| `موريكانتيل_يرورس_موريكانتيل_خطأ` | `morecantile.errors.MorecantileError` | دالة |
| `موريكانتيل_يرورس_نو_كوادكي_سوبورت` | `morecantile.errors.NoQuadkeySupport` | دالة |
| `موريكانتيل_يرورس_ينفاليد_زوم_خطأ` | `morecantile.errors.InvalidZoomError` | دالة |
| `موريكانتيل_يرورس_ينفاليد_لاتيتود_خطأ` | `morecantile.errors.InvalidLatitudeError` | دالة |
| `موريكانتيل_يرورس_ينفاليد_يدينتيفير` | `morecantile.errors.InvalidIdentifier` | دالة |
| `موريكانتيل_موديلس_LL_يبسيلون` | `morecantile.models.LL_EPSILON` | ثابت |
