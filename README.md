# مكتبة qn_scale_ble للغة APL

مكتبة qn_scale_ble للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `qn_scale_ble`.

## التثبيت

```
عمار مكتبة تحميل qn_scale_ble
```

أو من داخل مشروعك:

```apl
استورد qn_scale_ble
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `qn_scale_ble`، فلازم تكون متسطبة:

```
pip install qn_scale_ble
```

## الكلمات اللي بتضيفها

**62 عنصراً عربياً** (الدوال: 33، الثوابت: 29).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `قن_سكال_بل_بارسير_بارس` | `qn_scale_ble.parser.parse` | دالة |
| `قن_سكال_بل_بارسير_سكال_بيانات` | `qn_scale_ble.parser.ScaleData` | دالة |
| `قن_سكال_بل_بارسير_قن_سكال` | `qn_scale_ble.parser.QnScale` | دالة |
| `قن_سكال_بل_بارسير_قن_سكال_اسينك_إيقاف` | `qn_scale_ble.parser.QnScale.async_stop` | دالة |
| `قن_سكال_بل_بارسير_قن_سكال_اسينك_بدء` | `qn_scale_ble.parser.QnScale.async_start` | دالة |
| `قن_سكال_بل_بارسير_ويغت_ونيت` | `qn_scale_ble.parser.WeightUnit` | دالة |
| `قن_سكال_بل_بلويتوث_إنشاء_ادف_ريسيفير` | `qn_scale_ble.bluetooth.create_adv_receiver` | دالة |
| `قن_سكال_بل_بلويتوث_ادفيرتيسيمينت_ريسيفير` | `qn_scale_ble.bluetooth.AdvertisementReceiver` | دالة |
| `قن_سكال_بل_بلويتوث_ادفيرتيسيمينت_ريسيفير_إيقاف` | `qn_scale_ble.bluetooth.AdvertisementReceiver.stop` | دالة |
| `قن_سكال_بل_بلويتوث_ادفيرتيسيمينت_ريسيفير_بدء` | `qn_scale_ble.bluetooth.AdvertisementReceiver.start` | دالة |
| `قن_سكال_بل_بلويتوث_ادفيرتيسيمينت_ريسيفير_ضبط_ادف_رد_نداء` | `qn_scale_ble.bluetooth.AdvertisementReceiver.set_adv_callback` | دالة |
| `قن_سكال_بل_بلويتوث_ادفيرتيسيمينت_ريسيفير_ونسيت_ادف_رد_نداء` | `qn_scale_ble.bluetooth.AdvertisementReceiver.unset_adv_callback` | دالة |
| `قن_سكال_بل_بلويتوث_بلويتوث_سكانينج_نمط` | `qn_scale_ble.bluetooth.BluetoothScanningMode` | دالة |
| `قن_سكال_بل_بلويتوث_مجموع_تشيكسوم` | `qn_scale_ble.bluetooth.sum_checksum` | دالة |
| `قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس` | `qn_scale_ble.body_metrics.BodyMetrics` | دالة |
| `قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس_باسال_ميتابوليك_معدل` | `qn_scale_ble.body_metrics.BodyMetrics.basal_metabolic_rate` | دالة |
| `قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس_بروتين_بيرسينتاج` | `qn_scale_ble.body_metrics.BodyMetrics.protein_percentage` | دالة |
| `قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس_بمي_سكور` | `qn_scale_ble.body_metrics.BodyMetrics.bmi_score` | دالة |
| `قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس_بودي_فات_بيرسينتاج` | `qn_scale_ble.body_metrics.BodyMetrics.body_fat_percentage` | دالة |
| `قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس_بودي_ماس_فهرس` | `qn_scale_ble.body_metrics.BodyMetrics.body_mass_index` | دالة |
| `قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس_بودي_واتير_بيرسينتاج` | `qn_scale_ble.body_metrics.BodyMetrics.body_water_percentage` | دالة |
| `قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس_بون_ماس` | `qn_scale_ble.body_metrics.BodyMetrics.bone_mass` | دالة |
| `قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس_سكيليتال_موسكل_بيرسينتاج` | `qn_scale_ble.body_metrics.BodyMetrics.skeletal_muscle_percentage` | دالة |
| `قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس_سوبكوتانياوس_فات_بيرسينتاج` | `qn_scale_ble.body_metrics.BodyMetrics.subcutaneous_fat_percentage` | دالة |
| `قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس_فات_سكور` | `qn_scale_ble.body_metrics.BodyMetrics.fat_score` | دالة |
| `قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس_فات_فري_ويغت` | `qn_scale_ble.body_metrics.BodyMetrics.fat_free_weight` | دالة |
| `قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس_فيسيرال_فات_قيمة` | `qn_scale_ble.body_metrics.BodyMetrics.visceral_fat_value` | دالة |
| `قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس_موسكل_ماس` | `qn_scale_ble.body_metrics.BodyMetrics.muscle_mass` | دالة |
| `قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس_ميتابوليك_اج` | `qn_scale_ble.body_metrics.BodyMetrics.metabolic_age` | دالة |
| `قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس_هيلث_سكور` | `qn_scale_ble.body_metrics.BodyMetrics.health_score` | دالة |
| `قن_سكال_بل_بودي_ميتريكس_بودي_ميتريكس_ويغت_سكور` | `qn_scale_ble.body_metrics.BodyMetrics.weight_score` | دالة |
| `قن_سكال_بل_بودي_ميتريكس_سيكس` | `qn_scale_ble.body_metrics.Sex` | دالة |
| `قن_سكال_بل_بودي_ميتريكس_قن_سكال_ويث_بودي_ميتريكس` | `qn_scale_ble.body_metrics.QnScaleWithBodyMetrics` | دالة |
| `قن_سكال_بل_بارسير_SCALE_UNIX_تيميستامب_وفسيت` | `qn_scale_ble.parser.SCALE_UNIX_TIMESTAMP_OFFSET` | ثابت |
| `قن_سكال_بل_بارسير_SW_ريفيسيون_نص_تشاراكتيريستيك_UUID` | `qn_scale_ble.parser.SW_REVISION_STRING_CHARACTERISTIC_UUID` | ثابت |
| `قن_سكال_بل_بارسير_باتيري_LEVEL_تشاراكتيريستيك_UUID` | `qn_scale_ble.parser.BATTERY_LEVEL_CHARACTERISTIC_UUID` | ثابت |
| `قن_سكال_بل_بارسير_ديسبلي_UNIT_KEY` | `qn_scale_ble.parser.DISPLAY_UNIT_KEY` | ثابت |
| `قن_سكال_بل_بارسير_كوستوم1_ميسوريمينت_تشاراكتيريستيك_التيرناتيف` | `qn_scale_ble.parser.CUSTOM1_MEASUREMENT_CHARACTERISTIC_ALTERNATIVE` | ثابت |
| `قن_سكال_بل_بارسير_كوستوم3_ميسوريمينت_تشاراكتيريستيك_التيرناتيف` | `qn_scale_ble.parser.CUSTOM3_MEASUREMENT_CHARACTERISTIC_ALTERNATIVE` | ثابت |
| `قن_سكال_بل_بارسير_مانوفاكتورير_نص_تشاراكتيريستيك_UUID` | `qn_scale_ble.parser.MANUFACTURER_STRING_CHARACTERISTIC_UUID` | ثابت |
| `قن_سكال_بل_بارسير_ويغت_KEY` | `qn_scale_ble.parser.WEIGHT_KEY` | ثابت |
| `قن_سكال_بل_بارسير_ويغت_ميسوريمينت_سيرفيك_التيرناتيف` | `qn_scale_ble.parser.WEIGHT_MEASUREMENT_SERVICE_ALTERNATIVE` | ثابت |
| `قن_سكال_بل_بارسير_ويغت_ونيت_KG` | `qn_scale_ble.parser.WeightUnit.KG` | ثابت |
| `قن_سكال_بل_بارسير_ويغت_ونيت_LB` | `qn_scale_ble.parser.WeightUnit.LB` | ثابت |
| `قن_سكال_بل_بارسير_ويغت_ونيت_ST` | `qn_scale_ble.parser.WeightUnit.ST` | ثابت |
| `قن_سكال_بل_بارسير_يمبيدانك_KEY` | `qn_scale_ble.parser.IMPEDANCE_KEY` | ثابت |
| `قن_سكال_بل_بلويتوث_IS_LINUX` | `qn_scale_ble.bluetooth.IS_LINUX` | ثابت |
| `قن_سكال_بل_بلويتوث_IS_MACOS` | `qn_scale_ble.bluetooth.IS_MACOS` | ثابت |
| `قن_سكال_بل_بلويتوث_سيستيم` | `qn_scale_ble.bluetooth.SYSTEM` | ثابت |
| `قن_سكال_بل_بودي_ميتريكس_ويغت_KEY` | `qn_scale_ble.body_metrics.WEIGHT_KEY` | ثابت |
| `قن_سكال_بل_بودي_ميتريكس_يمبيدانك_KEY` | `qn_scale_ble.body_metrics.IMPEDANCE_KEY` | ثابت |
| `قن_سكال_بل_كونست_ALIRO_تشاراكتيريستيك_UUID` | `qn_scale_ble.const.ALIRO_CHARACTERISTIC_UUID` | ثابت |
| `قن_سكال_بل_كونست_SW_ريفيسيون_نص_تشاراكتيريستيك_UUID` | `qn_scale_ble.const.SW_REVISION_STRING_CHARACTERISTIC_UUID` | ثابت |
| `قن_سكال_بل_كونست_UNIT_حدّث_كوماند` | `qn_scale_ble.const.UNIT_UPDATE_COMMAND` | ثابت |
| `قن_سكال_بل_كونست_باتيري_LEVEL_تشاراكتيريستيك_UUID` | `qn_scale_ble.const.BATTERY_LEVEL_CHARACTERISTIC_UUID` | ثابت |
| `قن_سكال_بل_كونست_ديسبلي_UNIT_KEY` | `qn_scale_ble.const.DISPLAY_UNIT_KEY` | ثابت |
| `قن_سكال_بل_كونست_مانوفاكتورير_نص_تشاراكتيريستيك_UUID` | `qn_scale_ble.const.MANUFACTURER_STRING_CHARACTERISTIC_UUID` | ثابت |
| `قن_سكال_بل_كونست_ويغت_KEY` | `qn_scale_ble.const.WEIGHT_KEY` | ثابت |
| `قن_سكال_بل_كونست_ويغت_تشاراكتيريستيك_UUID_نوتيفي` | `qn_scale_ble.const.WEIGHT_CHARACTERISTIC_UUID_NOTIFY` | ثابت |
| `قن_سكال_بل_كونست_يمبيدانك_KEY` | `qn_scale_ble.const.IMPEDANCE_KEY` | ثابت |
| `قن_سكال_بل_ويغت_KEY` | `qn_scale_ble.WEIGHT_KEY` | ثابت |
| `قن_سكال_بل_يمبيدانك_KEY` | `qn_scale_ble.IMPEDANCE_KEY` | ثابت |
