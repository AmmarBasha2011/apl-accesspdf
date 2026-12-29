Last updated: 2026-12-24

# مكتبة accesspdf للغة APL

مكتبة accesspdf للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `accesspdf`.

## التثبيت

```
عمار مكتبة تحميل accesspdf
```

أو من داخل مشروعك:

```apl
استورد accesspdf
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `accesspdf`، فلازم تكون متسطبة:

```
pip install accesspdf
```

## الكلمات اللي بتضيفها

**137 عنصراً عربياً** (الدوال: 118، الثوابت: 19).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اكسيس_بي_دي_اف_إعداد_AI_إعداد` | `accesspdf.config.AIConfig` | دالة |
| `اكسيس_بي_دي_اف_إعداد_اكسيس_PDF_إعداد` | `accesspdf.config.AccessPDFConfig` | دالة |
| `اكسيس_بي_دي_اف_إعداد_اكسيس_PDF_إعداد_حمّل` | `accesspdf.config.AccessPDFConfig.load` | دالة |
| `اكسيس_بي_دي_اف_إعداد_اوتبوت_إعداد` | `accesspdf.config.OutputConfig` | دالة |
| `اكسيس_بي_دي_اف_التيكست_سيديكار_الت_نص_ينتري` | `accesspdf.alttext.sidecar.AltTextEntry` | دالة |
| `اكسيس_بي_دي_اف_التيكست_سيديكار_سيديكار_ماناجير` | `accesspdf.alttext.sidecar.SidecarManager` | دالة |
| `اكسيس_بي_دي_اف_التيكست_سيديكار_سيديكار_ماناجير_حمّل` | `accesspdf.alttext.sidecar.SidecarManager.load` | دالة |
| `اكسيس_بي_دي_اف_التيكست_سيديكار_سيديكار_ماناجير_حمّل_ور_إنشاء` | `accesspdf.alttext.sidecar.SidecarManager.load_or_create` | دالة |
| `اكسيس_بي_دي_اف_التيكست_سيديكار_سيديكار_ماناجير_ساف` | `accesspdf.alttext.sidecar.SidecarManager.save` | دالة |
| `اكسيس_بي_دي_اف_التيكست_سيديكار_سيديكار_ماناجير_سيديكار_مسار_فور` | `accesspdf.alttext.sidecar.SidecarManager.sidecar_path_for` | دالة |
| `اكسيس_بي_دي_اف_التيكست_سيديكار_سيديكار_ملف` | `accesspdf.alttext.sidecar.SidecarFile` | دالة |
| `اكسيس_بي_دي_اف_التيكست_سيديكار_سيديكار_ملف_ابروفيد_ينتريس` | `accesspdf.alttext.sidecar.SidecarFile.approved_entries` | دالة |
| `اكسيس_بي_دي_اف_التيكست_سيديكار_سيديكار_ملف_جلب_ينتري` | `accesspdf.alttext.sidecar.SidecarFile.get_entry` | دالة |
| `اكسيس_بي_دي_اف_التيكست_سيديكار_سيديكار_ملف_جلب_ينتري_حسب_يد` | `accesspdf.alttext.sidecar.SidecarFile.get_entry_by_id` | دالة |
| `اكسيس_بي_دي_اف_التيكست_سيديكار_سيديكار_ملف_نيدس_ريفيو_ينتريس` | `accesspdf.alttext.sidecar.SidecarFile.needs_review_entries` | دالة |
| `اكسيس_بي_دي_اف_التيكست_سيديكار_سيديكار_ملف_وبسيرت` | `accesspdf.alttext.sidecar.SidecarFile.upsert` | دالة |
| `اكسيس_بي_دي_اف_التيكست_يكستراكت_بريبار_فور_ي` | `accesspdf.alttext.extract.prepare_for_ai` | دالة |
| `اكسيس_بي_دي_اف_التيكست_يكستراكت_يكستراكت_كل_يماجيس` | `accesspdf.alttext.extract.extract_all_images` | دالة |
| `اكسيس_بي_دي_اف_التيكست_يكستراكت_يكستراكت_يماج` | `accesspdf.alttext.extract.extract_image` | دالة |
| `اكسيس_بي_دي_اف_التيكست_ينجيكتور_ينجيكت_الت_نص` | `accesspdf.alttext.injector.inject_alt_text` | دالة |
| `اكسيس_بي_دي_اف_اناليزير_PDF_اناليزير` | `accesspdf.analyzer.PDFAnalyzer` | دالة |
| `اكسيس_بي_دي_اف_اناليزير_PDF_اناليزير_اناليز` | `accesspdf.analyzer.PDFAnalyzer.analyze` | دالة |
| `اكسيس_بي_دي_اف_بروسيسورس_أساس_بروسيسور` | `accesspdf.processors.base.Processor` | دالة |
| `اكسيس_بي_دي_اف_بروسيسورس_أساس_بروسيسور_بروسيس` | `accesspdf.processors.base.Processor.process` | دالة |
| `اكسيس_بي_دي_اف_بروسيسورس_بوكماركس_بوكماركس_بروسيسور` | `accesspdf.processors.bookmarks.BookmarksProcessor` | دالة |
| `اكسيس_بي_دي_اف_بروسيسورس_بوكماركس_بوكماركس_بروسيسور_بروسيس` | `accesspdf.processors.bookmarks.BookmarksProcessor.process` | دالة |
| `اكسيس_بي_دي_اف_بروسيسورس_تابليس_تابل_جريد` | `accesspdf.processors.tables.TableGrid` | دالة |
| `اكسيس_بي_دي_اف_بروسيسورس_تابليس_تابليس_بروسيسور` | `accesspdf.processors.tables.TablesProcessor` | دالة |
| `اكسيس_بي_دي_اف_بروسيسورس_تابليس_تابليس_بروسيسور_بروسيس` | `accesspdf.processors.tables.TablesProcessor.process` | دالة |
| `اكسيس_بي_دي_اف_بروسيسورس_تاجير_تاجير_بروسيسور` | `accesspdf.processors.tagger.TaggerProcessor` | دالة |
| `اكسيس_بي_دي_اف_بروسيسورس_تاجير_تاجير_بروسيسور_بروسيس` | `accesspdf.processors.tagger.TaggerProcessor.process` | دالة |
| `اكسيس_بي_دي_اف_بروسيسورس_ريدينج_وردير_ريدينج_وردير_بروسيسور` | `accesspdf.processors.reading_order.ReadingOrderProcessor` | دالة |
| `اكسيس_بي_دي_اف_بروسيسورس_ريدينج_وردير_ريدينج_وردير_بروسيسور_بروسيس` | `accesspdf.processors.reading_order.ReadingOrderProcessor.process` | دالة |
| `اكسيس_بي_دي_اف_بروسيسورس_لينكس_لينكس_بروسيسور` | `accesspdf.processors.links.LinksProcessor` | دالة |
| `اكسيس_بي_دي_اف_بروسيسورس_لينكس_لينكس_بروسيسور_بروسيس` | `accesspdf.processors.links.LinksProcessor.process` | دالة |
| `اكسيس_بي_دي_اف_بروسيسورس_ميتاداتا_ميتاداتا_بروسيسور` | `accesspdf.processors.metadata.MetadataProcessor` | دالة |
| `اكسيس_بي_دي_اف_بروسيسورس_ميتاداتا_ميتاداتا_بروسيسور_بروسيس` | `accesspdf.processors.metadata.MetadataProcessor.process` | دالة |
| `اكسيس_بي_دي_اف_بروسيسورس_هيدينجس_هيدينجس_بروسيسور` | `accesspdf.processors.headings.HeadingsProcessor` | دالة |
| `اكسيس_بي_دي_اف_بروسيسورس_هيدينجس_هيدينجس_بروسيسور_بروسيس` | `accesspdf.processors.headings.HeadingsProcessor.process` | دالة |
| `اكسيس_بي_دي_اف_بروفيديرس_أساس_الت_نص_جينيراتور` | `accesspdf.providers.base.AltTextGenerator` | دالة |
| `اكسيس_بي_دي_اف_بروفيديرس_أساس_الت_نص_جينيراتور_جينيرات` | `accesspdf.providers.base.AltTextGenerator.generate` | دالة |
| `اكسيس_بي_دي_اف_بروفيديرس_أساس_الت_نص_جينيراتور_هل_افيلابل` | `accesspdf.providers.base.AltTextGenerator.is_available` | دالة |
| `اكسيس_بي_دي_اف_بروفيديرس_أساس_الت_نص_نتيجة` | `accesspdf.providers.base.AltTextResult` | دالة |
| `اكسيس_بي_دي_اف_بروفيديرس_أساس_يماج_كونتيكست` | `accesspdf.providers.base.ImageContext` | دالة |
| `اكسيس_بي_دي_اف_بروفيديرس_انثروبيك_انثروبيك_بروفيدير` | `accesspdf.providers.anthropic.AnthropicProvider` | دالة |
| `اكسيس_بي_دي_اف_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_جينيرات` | `accesspdf.providers.anthropic.AnthropicProvider.generate` | دالة |
| `اكسيس_بي_دي_اف_بروفيديرس_انثروبيك_انثروبيك_بروفيدير_هل_افيلابل` | `accesspdf.providers.anthropic.AnthropicProvider.is_available` | دالة |
| `اكسيس_بي_دي_اف_بروفيديرس_جلب_بروفيدير` | `accesspdf.providers.get_provider` | دالة |
| `اكسيس_بي_دي_اف_بروفيديرس_جيميني_جيميني_بروفيدير` | `accesspdf.providers.gemini.GeminiProvider` | دالة |
| `اكسيس_بي_دي_اف_بروفيديرس_جيميني_جيميني_بروفيدير_بريفليغت` | `accesspdf.providers.gemini.GeminiProvider.preflight` | دالة |
| `اكسيس_بي_دي_اف_بروفيديرس_جيميني_جيميني_بروفيدير_جينيرات` | `accesspdf.providers.gemini.GeminiProvider.generate` | دالة |
| `اكسيس_بي_دي_اف_بروفيديرس_جيميني_جيميني_بروفيدير_هل_افيلابل` | `accesspdf.providers.gemini.GeminiProvider.is_available` | دالة |
| `اكسيس_بي_دي_اف_بروفيديرس_قائمة_افيلابل` | `accesspdf.providers.list_available` | دالة |
| `اكسيس_بي_دي_اف_بروفيديرس_نوب_نو_وب_بروفيدير` | `accesspdf.providers.noop.NoOpProvider` | دالة |
| `اكسيس_بي_دي_اف_بروفيديرس_نوب_نو_وب_بروفيدير_جينيرات` | `accesspdf.providers.noop.NoOpProvider.generate` | دالة |
| `اكسيس_بي_دي_اف_بروفيديرس_نوب_نو_وب_بروفيدير_هل_افيلابل` | `accesspdf.providers.noop.NoOpProvider.is_available` | دالة |
| `اكسيس_بي_دي_اف_بروفيديرس_وبيني_افتح_AI_بروفيدير` | `accesspdf.providers.openai.OpenAIProvider` | دالة |
| `اكسيس_بي_دي_اف_بروفيديرس_وبيني_افتح_AI_بروفيدير_جينيرات` | `accesspdf.providers.openai.OpenAIProvider.generate` | دالة |
| `اكسيس_بي_دي_اف_بروفيديرس_وبيني_افتح_AI_بروفيدير_هل_افيلابل` | `accesspdf.providers.openai.OpenAIProvider.is_available` | دالة |
| `اكسيس_بي_دي_اف_بروفيديرس_ولاما_ولاما_بروفيدير` | `accesspdf.providers.ollama.OllamaProvider` | دالة |
| `اكسيس_بي_دي_اف_بروفيديرس_ولاما_ولاما_بروفيدير_بريفليغت` | `accesspdf.providers.ollama.OllamaProvider.preflight` | دالة |
| `اكسيس_بي_دي_اف_بروفيديرس_ولاما_ولاما_بروفيدير_جينيرات` | `accesspdf.providers.ollama.OllamaProvider.generate` | دالة |
| `اكسيس_بي_دي_اف_بروفيديرس_ولاما_ولاما_بروفيدير_هل_افيلابل` | `accesspdf.providers.ollama.OllamaProvider.is_available` | دالة |
| `اكسيس_بي_دي_اف_بيبيلين_ريجيستير_بروسيسور` | `accesspdf.pipeline.register_processor` | دالة |
| `اكسيس_بي_دي_اف_بيبيلين_شغّل_بيبيلين` | `accesspdf.pipeline.run_pipeline` | دالة |
| `اكسيس_بي_دي_اف_ريبورتير_اكتب_جسون_ريبورت` | `accesspdf.reporter.write_json_report` | دالة |
| `اكسيس_بي_دي_اف_ريبورتير_اكتب_ماركدون_ريبورت` | `accesspdf.reporter.write_markdown_report` | دالة |
| `اكسيس_بي_دي_اف_ريبورتير_فورمات_ريميدياتيون_سوماري` | `accesspdf.reporter.format_remediation_summary` | دالة |
| `اكسيس_بي_دي_اف_ريفيو_اب_ريفيو_اب` | `accesspdf.review.app.ReviewApp` | دالة |
| `اكسيس_بي_دي_اف_ريفيو_اب_ريفيو_اب_اكتيون_ابروف` | `accesspdf.review.app.ReviewApp.action_approve` | دالة |
| `اكسيس_بي_دي_اف_ريفيو_اب_ريفيو_اب_اكتيون_التالي_يماج` | `accesspdf.review.app.ReviewApp.action_next_image` | دالة |
| `اكسيس_بي_دي_اف_ريفيو_اب_ريفيو_اب_اكتيون_بريف_يماج` | `accesspdf.review.app.ReviewApp.action_prev_image` | دالة |
| `اكسيس_بي_دي_اف_ريفيو_اب_ريفيو_اب_اكتيون_ساف` | `accesspdf.review.app.ReviewApp.action_save` | دالة |
| `اكسيس_بي_دي_اف_ريفيو_اب_ريفيو_اب_اكتيون_ساف_اند_يكسيت` | `accesspdf.review.app.ReviewApp.action_save_and_exit` | دالة |
| `اكسيس_بي_دي_اف_ريفيو_اب_ريفيو_اب_اكتيون_مارك_ديكوراتيف` | `accesspdf.review.app.ReviewApp.action_mark_decorative` | دالة |
| `اكسيس_بي_دي_اف_ريفيو_اب_ريفيو_اب_عند_بوتون_بريسيد` | `accesspdf.review.app.ReviewApp.on_button_pressed` | دالة |
| `اكسيس_بي_دي_اف_ريفيو_اب_ريفيو_اب_عند_ماونت` | `accesspdf.review.app.ReviewApp.on_mount` | دالة |
| `اكسيس_بي_دي_اف_ريفيو_اب_ريفيو_اب_كومبوس` | `accesspdf.review.app.ReviewApp.compose` | دالة |
| `اكسيس_بي_دي_اف_ريفيو_رينديرير_ريندير_يماج` | `accesspdf.review.renderer.render_image` | دالة |
| `اكسيس_بي_دي_اف_ريفيو_رينديرير_ريندير_يماج_بلين` | `accesspdf.review.renderer.render_image_plain` | دالة |
| `اكسيس_بي_دي_اف_ريفيو_رينديرير_يماج_ديمينسيونس_نص` | `accesspdf.review.renderer.image_dimensions_text` | دالة |
| `اكسيس_بي_دي_اف_ريفيو_ويدجيتس_الت_نص_يديتور` | `accesspdf.review.widgets.AltTextEditor` | دالة |
| `اكسيس_بي_دي_اف_ريفيو_ويدجيتس_الت_نص_يديتور_كومبوس` | `accesspdf.review.widgets.AltTextEditor.compose` | دالة |
| `اكسيس_بي_دي_اف_ريفيو_ويدجيتس_ستاتوس_سيليكتور` | `accesspdf.review.widgets.StatusSelector` | دالة |
| `اكسيس_بي_دي_اف_ريفيو_ويدجيتس_ستاتوس_سيليكتور_جلب_ستاتوس` | `accesspdf.review.widgets.StatusSelector.get_status` | دالة |
| `اكسيس_بي_دي_اف_ريفيو_ويدجيتس_ستاتوس_سيليكتور_ضبط_ستاتوس` | `accesspdf.review.widgets.StatusSelector.set_status` | دالة |
| `اكسيس_بي_دي_اف_ريفيو_ويدجيتس_ستاتوس_سيليكتور_كومبوس` | `accesspdf.review.widgets.StatusSelector.compose` | دالة |
| `اكسيس_بي_دي_اف_ريفيو_ويدجيتس_معلومات_بانيل` | `accesspdf.review.widgets.InfoPanel` | دالة |
| `اكسيس_بي_دي_اف_ريفيو_ويدجيتس_معلومات_بانيل_ريندير` | `accesspdf.review.widgets.InfoPanel.render` | دالة |
| `اكسيس_بي_دي_اف_ريفيو_ويدجيتس_نافيجاتيون_بار` | `accesspdf.review.widgets.NavigationBar` | دالة |
| `اكسيس_بي_دي_اف_ريفيو_ويدجيتس_نافيجاتيون_بار_كومبوس` | `accesspdf.review.widgets.NavigationBar.compose` | دالة |
| `اكسيس_بي_دي_اف_ريفيو_ويدجيتس_نافيجاتيون_بار_واتش_بروجريس` | `accesspdf.review.widgets.NavigationBar.watch_progress` | دالة |
| `اكسيس_بي_دي_اف_ريفيو_ويدجيتس_يماج_بريفيو` | `accesspdf.review.widgets.ImagePreview` | دالة |
| `اكسيس_بي_دي_اف_ريفيو_ويدجيتس_يماج_بريفيو_ريندير` | `accesspdf.review.widgets.ImagePreview.render` | دالة |
| `اكسيس_بي_دي_اف_كلي_باتش` | `accesspdf.cli.batch` | دالة |
| `اكسيس_بي_دي_اف_كلي_بروفيديرس` | `accesspdf.cli.providers` | دالة |
| `اكسيس_بي_دي_اف_كلي_تشيك` | `accesspdf.cli.check` | دالة |
| `اكسيس_بي_دي_اف_كلي_جينيرات_الت_نص` | `accesspdf.cli.generate_alt_text` | دالة |
| `اكسيس_بي_دي_اف_كلي_ريفيو` | `accesspdf.cli.review` | دالة |
| `اكسيس_بي_دي_اف_كلي_سيرف` | `accesspdf.cli.serve` | دالة |
| `اكسيس_بي_دي_اف_كلي_فيرسيون_رد_نداء` | `accesspdf.cli.version_callback` | دالة |
| `اكسيس_بي_دي_اف_كلي_فيكس` | `accesspdf.cli.fix` | دالة |
| `اكسيس_بي_دي_اف_كلي_مين` | `accesspdf.cli.main` | دالة |
| `اكسيس_بي_دي_اف_موديلس_اكسيسيبيليتي_يسوي` | `accesspdf.models.AccessibilityIssue` | دالة |
| `اكسيس_بي_دي_اف_موديلس_الت_نص_ستاتوس` | `accesspdf.models.AltTextStatus` | دالة |
| `اكسيس_بي_دي_اف_موديلس_اناليسيس_نتيجة` | `accesspdf.models.AnalysisResult` | دالة |
| `اكسيس_بي_دي_اف_موديلس_باتش_نتيجة` | `accesspdf.models.BatchResult` | دالة |
| `اكسيس_بي_دي_اف_موديلس_بروسيسور_نتيجة` | `accesspdf.models.ProcessorResult` | دالة |
| `اكسيس_بي_دي_اف_موديلس_تاج_معلومات` | `accesspdf.models.TagInfo` | دالة |
| `اكسيس_بي_دي_اف_موديلس_ريميدياتيون_نتيجة` | `accesspdf.models.RemediationResult` | دالة |
| `اكسيس_بي_دي_اف_موديلس_سيفيريتي` | `accesspdf.models.Severity` | دالة |
| `اكسيس_بي_دي_اف_موديلس_يماج_معلومات` | `accesspdf.models.ImageInfo` | دالة |
| `اكسيس_بي_دي_اف_وتيلس_كونتراست_بارس_بدف_كولور` | `accesspdf.utils.contrast.parse_pdf_color` | دالة |
| `اكسيس_بي_دي_اف_وتيلس_كونتراست_باسيس_ا` | `accesspdf.utils.contrast.passes_aa` | دالة |
| `اكسيس_بي_دي_اف_وتيلس_كونتراست_ريلاتيف_لومينانك` | `accesspdf.utils.contrast.relative_luminance` | دالة |
| `اكسيس_بي_دي_اف_وتيلس_كونتراست_كونتراست_راتيو` | `accesspdf.utils.contrast.contrast_ratio` | دالة |
| `اكسيس_بي_دي_اف_وريتير_فيناليز_اوتبوت` | `accesspdf.writer.finalize_output` | دالة |
| `اكسيس_بي_دي_اف_ويب_اب_إنشاء_اب` | `accesspdf.web.app.create_app` | دالة |
| `اكسيس_بي_دي_اف_ريفيو_اب_ريفيو_اب_CSS` | `accesspdf.review.app.ReviewApp.CSS` | ثابت |
| `اكسيس_بي_دي_اف_ريفيو_اب_ريفيو_اب_TITLE` | `accesspdf.review.app.ReviewApp.TITLE` | ثابت |
| `اكسيس_بي_دي_اف_ريفيو_ويدجيتس_الت_نص_يديتور_افتراضي_CSS` | `accesspdf.review.widgets.AltTextEditor.DEFAULT_CSS` | ثابت |
| `اكسيس_بي_دي_اف_ريفيو_ويدجيتس_ستاتوس_سيليكتور_افتراضي_CSS` | `accesspdf.review.widgets.StatusSelector.DEFAULT_CSS` | ثابت |
| `اكسيس_بي_دي_اف_ريفيو_ويدجيتس_معلومات_بانيل_افتراضي_CSS` | `accesspdf.review.widgets.InfoPanel.DEFAULT_CSS` | ثابت |
| `اكسيس_بي_دي_اف_ريفيو_ويدجيتس_نافيجاتيون_بار_افتراضي_CSS` | `accesspdf.review.widgets.NavigationBar.DEFAULT_CSS` | ثابت |
| `اكسيس_بي_دي_اف_ريفيو_ويدجيتس_يماج_بريفيو_افتراضي_CSS` | `accesspdf.review.widgets.ImagePreview.DEFAULT_CSS` | ثابت |
| `اكسيس_بي_دي_اف_موديلس_الت_نص_ستاتوس_NEEDS_ريفيو` | `accesspdf.models.AltTextStatus.NEEDS_REVIEW` | ثابت |
| `اكسيس_بي_دي_اف_موديلس_الت_نص_ستاتوس_ابروفيد` | `accesspdf.models.AltTextStatus.APPROVED` | ثابت |
| `اكسيس_بي_دي_اف_موديلس_الت_نص_ستاتوس_ديكوراتيف` | `accesspdf.models.AltTextStatus.DECORATIVE` | ثابت |
| `اكسيس_بي_دي_اف_موديلس_سيفيريتي_ERROR` | `accesspdf.models.Severity.ERROR` | ثابت |
| `اكسيس_بي_دي_اف_موديلس_سيفيريتي_INFO` | `accesspdf.models.Severity.INFO` | ثابت |
| `اكسيس_بي_دي_اف_موديلس_سيفيريتي_وارنينج` | `accesspdf.models.Severity.WARNING` | ثابت |
| `اكسيس_بي_دي_اف_ويب_اب_STAGE_DONE` | `accesspdf.web.app.STAGE_DONE` | ثابت |
| `اكسيس_بي_دي_اف_ويب_اب_STAGE_ERROR` | `accesspdf.web.app.STAGE_ERROR` | ثابت |
| `اكسيس_بي_دي_اف_ويب_اب_STAGE_اناليزينج` | `accesspdf.web.app.STAGE_ANALYZING` | ثابت |
| `اكسيس_بي_دي_اف_ويب_اب_STAGE_فيكسينج` | `accesspdf.web.app.STAGE_FIXING` | ثابت |
| `اكسيس_بي_دي_اف_ويب_اب_STAGE_لودينج` | `accesspdf.web.app.STAGE_LOADING` | ثابت |
| `اكسيس_بي_دي_اف_ويب_اب_STAGE_وبلودينج` | `accesspdf.web.app.STAGE_UPLOADING` | ثابت |
