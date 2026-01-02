generate_example_data/
├── constants.py             # Global paths and shared constants
├── generate_example_data.py # ✅ Main script to generate all data
├── helpers.py               # Shared helper functions
├── registers.py             # Registry data generation (diagnoses, meds, surgeries)
├── sp.py                    # Source provider (hospital) data generation


To run:
in the env:
in the First ehrmeds folder
python -m tests.generate_example_data.generate_example_data



| File                        | Description |
|-----------------------------|-------------|
| `kontakter.parquet`        | Clinical contact metadata, includes contact ID (`dw_ek_kontakt`), patient ID, timestamps, and diagnosis |
| `forloeb.parquet`          | Care episodes per patient, defines longer treatment periods |

این یک متادیتای رجیستری هست که برای درک ارتباط بین رکوردهای رجیستری استفاده می‌شه.
forløb (Care Episode) چیست؟

در سیستم سلامت دانمارک، داده‌های رجیستری معمولاً به شکل event-level ذخیره می‌شن:

هر تشخیص یک رکورد جداست

هر پروسیجر یک رکورد جداست

هر تماس با بیمارستان یک رکورد جداست

اما این رکوردها لزوماً مشخص نمی‌کنن که کدام رویدادها به یک دوره درمانی (episode) تعلق دارن.

برای همین، دانمارک یک مفهوم بالادستی تعریف کرده به نام:

Forløb = دوره‌ی درمانی / مسیر مراقبتی یک بیمار

این یک ساختار سازمانی است، نه داده‌ی EHR.

forloeb.parquet

یک فایل کمکی (metadata) هست که:

✅ در کنار داده‌های رجیستری استفاده می‌شود
❌ در EHR استفاده نمی‌شود
❌ خودش داده‌ی بالینی (clinical event) نیست

Patient
  │
  └── forloeb (episode)
         │
         └── kontakt (visit/contact)
                ├── diagnosis (diagnoser.asc)
                ├── procedure (procedurer_kirurgi.asc)
                └── medication (epikur.parquet)



| `diagnoser.asc`            | Register-based diagnoses, linked via `dw_ek_kontakt` |
| `epikur.parquet`           | Register-based medications (with VNR codes) |
| `procedurer_kirurgi.asc` / `procedurer_andre.asc` | Register-based surgical and non-surgical procedures |
| `laegemiddeloplysninger.asc` | Mapping from VNR code to actual medication name |