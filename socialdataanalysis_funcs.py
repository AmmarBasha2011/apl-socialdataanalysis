"""مولّد تلقائياً — مكتبة socialdataanalysis لـ APL.

مكتبة socialdataanalysis للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية socialdataanalysis، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SOCIALDATAANALYSIS_FUNCS = {
    "سوسيالداتاناليسيس_اسوسياتيون_افاليار_اسوسياكاو_كونديسيونال": "socialdataanalysis.association.avaliar_associacao_condicional",
    "سوسيالداتاناليسيس_اسوسياتيون_افاليار_هوموجينيداد_ودس_راتيو": "socialdataanalysis.association.avaliar_homogeneidade_odds_ratio",
    "سوسيالداتاناليسيس_اسوسياتيون_افاليار_ينديبيندينسيا_كونديسيونال": "socialdataanalysis.association.avaliar_independencia_condicional",
    "سوسيالداتاناليسيس_اسوسياتيون_اناليس_كوريسبوندينسيا_مولتيبلا_ي_جرافيكو": "socialdataanalysis.association.analise_correspondencia_multipla_e_grafico",
    "سوسيالداتاناليسيس_اسوسياتيون_اناليس_كوريسبوندينسيا_ي_جرافيكو": "socialdataanalysis.association.analise_correspondencia_e_grafico",
    "سوسيالداتاناليسيس_اسوسياتيون_اناليسار_فريكوينسياس_يسبيراداس": "socialdataanalysis.association.analisar_frequencias_esperadas",
    "سوسيالداتاناليسيس_اسوسياتيون_اناليسار_فريكوينسياس_يسبيراداس_OLD": "socialdataanalysis.association.analisar_frequencias_esperadas_OLD",
    "سوسيالداتاناليسيس_اسوسياتيون_اناليسار_ينديبيندينسيا_فاريافيس_تابيلا_كونتينجينسيا": "socialdataanalysis.association.analisar_independencia_variaveis_tabela_contingencia",
    "سوسيالداتاناليسيس_اسوسياتيون_اناليسار_ينديبيندينسيا_فاريافيس_تابيلا_كونتينجينسيا_OLD": "socialdataanalysis.association.analisar_independencia_variaveis_tabela_contingencia_OLD",
    "سوسيالداتاناليسيس_اسوسياتيون_بلوت_ستاكيد_بار_تشارت": "socialdataanalysis.association.plot_stacked_bar_chart",
    "سوسيالداتاناليسيس_اسوسياتيون_بلوت_ستاكيد_بار_تشارت_OLD": "socialdataanalysis.association.plot_stacked_bar_chart_OLD",
    "سوسيالداتاناليسيس_اسوسياتيون_بيرفيل_فاريافيس": "socialdataanalysis.association.perfil_variaveis",
    "سوسيالداتاناليسيس_اسوسياتيون_جيرار_تابيلا_كونتينجينسيا": "socialdataanalysis.association.gerar_tabela_contingencia",
    "سوسيالداتاناليسيس_اسوسياتيون_ديتالهار_ريسولتادوس_اناليس_كوريسبوندينسيا": "socialdataanalysis.association.detalhar_resultados_analise_correspondencia",
    "سوسيالداتاناليسيس_اسوسياتيون_ديتالهار_ريسولتادوس_اناليس_كوريسبوندينسيا_مولتيبلا": "socialdataanalysis.association.detalhar_resultados_analise_correspondencia_multipla",
    "سوسيالداتاناليسيس_اسوسياتيون_ديكومبور_تابيلا_كونتينجينسيا": "socialdataanalysis.association.decompor_tabela_contingencia",
    "سوسيالداتاناليسيس_اسوسياتيون_ريسولفير_سيستيما_يكواكويس_دادا_فاريافيل_تابيلا_كونتينجينسيا": "socialdataanalysis.association.resolver_sistema_equacoes_dada_variavel_tabela_contingencia",
    "سوسيالداتاناليسيس_اسوسياتيون_ريليزار_اناليس_كوريسبوندينسيا": "socialdataanalysis.association.realizar_analise_correspondencia",
    "سوسيالداتاناليسيس_اسوسياتيون_ريليزار_اناليس_كوريسبوندينسيا_مولتيبلا": "socialdataanalysis.association.realizar_analise_correspondencia_multipla",
    "سوسيالداتاناليسيس_اسوسياتيون_كالكولار_ديستريبويكاو_بروبابيليداديس_ي_ديسيساو_هيبوتيس": "socialdataanalysis.association.calcular_distribuicao_probabilidades_e_decisao_hipotese",
    "سوسيالداتاناليسيس_اسوسياتيون_كالكولار_ديستريبويكاو_بروبابيليداديس_ي_ديسيساو_هيبوتيس_OLD": "socialdataanalysis.association.calcular_distribuicao_probabilidades_e_decisao_hipotese_OLD",
    "سوسيالداتاناليسيس_اسوسياتيون_كالكولار_ودس_راتيو_رازاو_ريسكو_ديسكريبانسيا": "socialdataanalysis.association.calcular_odds_ratio_razao_risco_discrepancia",
    "سوسيالداتاناليسيس_اسوسياتيون_كالكولار_ودس_راتيو_رازاو_ريسكو_ديسكريبانسيا_جديد": "socialdataanalysis.association.calcular_odds_ratio_razao_risco_discrepancia_New",
    "سوسيالداتاناليسيس_اسوسياتيون_كالكولار_ي_يكسيبير_ودس_راتيوس_لم": "socialdataanalysis.association.calcular_e_exibir_odds_ratios_llm",
    "سوسيالداتاناليسيس_اسوسياتيون_كالكولار_ي_يكسيبير_ودس_راتيوس_لم_OLD": "socialdataanalysis.association.calcular_e_exibir_odds_ratios_llm_OLD",
    "سوسيالداتاناليسيس_اسوسياتيون_كريار_تابيلا_كونتينجينسيا_يكسبانديدا_لم": "socialdataanalysis.association.criar_tabela_contingencia_expandida_llm",
    "سوسيالداتاناليسيس_اسوسياتيون_كريار_تابيلا_كونتينجينسيا_يكسبانديدا_لم_OLD": "socialdataanalysis.association.criar_tabela_contingencia_expandida_llm_OLD",
    "سوسيالداتاناليسيس_اسوسياتيون_كومبليمينتار_تابيلا_كونتينجينسيا_كوم_اناليس_يستاتيستيكا": "socialdataanalysis.association.complementar_tabela_contingencia_com_analise_estatistica",
    "سوسيالداتاناليسيس_اسوسياتيون_كومبليمينتار_ي_فيلترار_تابيلاس_كونتينجينسيا": "socialdataanalysis.association.complementar_e_filtrar_tabelas_contingencia",
    "سوسيالداتاناليسيس_اسوسياتيون_كومبليمينتار_ي_فيلترار_تابيلاس_كونتينجينسيا_OLD": "socialdataanalysis.association.complementar_e_filtrar_tabelas_contingencia_OLD",
    "سوسيالداتاناليسيس_اسوسياتيون_يليميناكاو_ريفيرسا_كوم_كومباراكاو_لم": "socialdataanalysis.association.eliminacao_reversa_com_comparacao_llm",
    "سوسيالداتاناليسيس_اسوسياتيون_يليميناكاو_ريفيرسا_كوم_كومباراكاو_لم_OLD": "socialdataanalysis.association.eliminacao_reversa_com_comparacao_llm_OLD",
    "سوسيالداتاناليسيس_داتابريبروسيسينج_ابلي_كاس_ويغتس": "socialdataanalysis.datapreprocessing.apply_case_weights",
    "سوسيالداتاناليسيس_داتابريبروسيسينج_بادرونيزار_كولوناس": "socialdataanalysis.datapreprocessing.padronizar_colunas",
    "سوسيالداتاناليسيس_داتابريبروسيسينج_ترانسفورمار_يسكالا": "socialdataanalysis.datapreprocessing.transformar_escala",
    "سوسيالداتاناليسيس_داتابريبروسيسينج_قسّم_داتاسيت": "socialdataanalysis.datapreprocessing.split_dataset",
    "سوسيالداتاناليسيس_داتابريبروسيسينج_ينفيرتير_يسكالا": "socialdataanalysis.datapreprocessing.inverter_escala",
    "سوسيالداتاناليسيس_داتاكويسيتيون_دونلود_اند_حمّل_ساف_ملف": "socialdataanalysis.dataacquisition.download_and_load_sav_file",
    "سوسيالداتاناليسيس_داتاميسينجتريتمينت_اناليز_ميسينج_بيانات": "socialdataanalysis.datamissingtreatment.analyze_missing_data",
    "سوسيالداتاناليسيس_داتاميسينجتريتمينت_بيرفورم_مولتيبل_يمبوتاتيون": "socialdataanalysis.datamissingtreatment.perform_multiple_imputation",
    "سوسيالداتاناليسيس_داتاميسينجتريتمينت_جينيرات_ابسينت_بريسينت_تيست": "socialdataanalysis.datamissingtreatment.generate_absent_present_ttest",
    "سوسيالداتاناليسيس_داتاميسينجتريتمينت_جينيرات_تابولار_ميسينج_تابل": "socialdataanalysis.datamissingtreatment.generate_tabular_missing_table",
    "سوسيالداتاناليسيس_داتاميسينجتريتمينت_جينيرات_ميسينج_يكستريم_تابل": "socialdataanalysis.datamissingtreatment.generate_missing_extreme_table",
    "سوسيالداتاناليسيس_داتاميسينجتريتمينت_ديسبلي_بيرويس_إحصاءات": "socialdataanalysis.datamissingtreatment.display_pairwise_statistics",
    "سوسيالداتاناليسيس_داتاميسينجتريتمينت_ديسبلي_ليستويس_إحصاءات": "socialdataanalysis.datamissingtreatment.display_listwise_statistics",
    "سوسيالداتاناليسيس_داتاميسينجتريتمينت_سوماريز_ميسينج_بيانات": "socialdataanalysis.datamissingtreatment.summarize_missing_data",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_CART_نود": "socialdataanalysis.clusteranalysis.CARTNode",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_CART_نود_أضف_يدجيس": "socialdataanalysis.clusteranalysis.CARTNode.add_edges",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_CART_نود_بريديكت": "socialdataanalysis.clusteranalysis.CARTNode.predict",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_CHAID_نود": "socialdataanalysis.clusteranalysis.CHAIDNode",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_CHAID_نود_أضف_يدجيس": "socialdataanalysis.clusteranalysis.CHAIDNode.add_edges",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_CHAID_نود_بريديكت": "socialdataanalysis.clusteranalysis.CHAIDNode.predict",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_اسيجن_نوديس": "socialdataanalysis.clusteranalysis.assign_nodes",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_بريديكت": "socialdataanalysis.clusteranalysis.predict",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_بلوت_بيرجريد_ويث_كلوستيرس": "socialdataanalysis.clusteranalysis.plot_pairgrid_with_clusters",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_بلوت_تسن_كلوستيرس_ينتيراكتيف": "socialdataanalysis.clusteranalysis.plot_tsne_clusters_interactive",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_بلوت_ديندروجرام": "socialdataanalysis.clusteranalysis.plot_dendrogram",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_بلوت_ديندروجرام_OLD": "socialdataanalysis.clusteranalysis.plot_dendrogram_OLD",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_بلوت_يلبو_ميثود_بلوتلي": "socialdataanalysis.clusteranalysis.plot_elbow_method_plotly",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_بيرفورم_كمينس": "socialdataanalysis.clusteranalysis.perform_kmeans",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_بيرفورم_كمينس_انوفا": "socialdataanalysis.clusteranalysis.perform_kmeans_anova",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_جينيرات_بروفيت_سوماري": "socialdataanalysis.clusteranalysis.generate_profit_summary",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_جينيرات_بريديكتيد_بروبابيليتي_تابل": "socialdataanalysis.clusteranalysis.generate_predicted_probability_table",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_جينيرات_جين_تابل": "socialdataanalysis.clusteranalysis.generate_gain_table",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_جينيرات_ريسك_تابل": "socialdataanalysis.clusteranalysis.generate_risk_table",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_جينيرات_كلاسيفيكاتيون_ريبورت": "socialdataanalysis.clusteranalysis.generate_classification_report",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_ديسيسيون_تري_نود": "socialdataanalysis.clusteranalysis.DecisionTreeNode",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_ديسيسيون_تري_نود_أضف_يدجيس": "socialdataanalysis.clusteranalysis.DecisionTreeNode.add_edges",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_ديسيسيون_تري_نود_بريديكت": "socialdataanalysis.clusteranalysis.DecisionTreeNode.predict",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_فيت_تشيد": "socialdataanalysis.clusteranalysis.fit_chaid",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_فيت_كارت": "socialdataanalysis.clusteranalysis.fit_cart",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_فيسواليز_تري": "socialdataanalysis.clusteranalysis.visualize_tree",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_كالكولات_بريفالينك_راتيوس": "socialdataanalysis.clusteranalysis.calculate_prevalence_ratios",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_كالكولات_فاريابل_يمبورتانك": "socialdataanalysis.clusteranalysis.calculate_variable_importance",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_كلوستير_فارياتيون_اناليسيس": "socialdataanalysis.clusteranalysis.cluster_variation_analysis",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_كلوستير_ميمبيرشيب_اناليسيس": "socialdataanalysis.clusteranalysis.cluster_membership_analysis",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_كلوستير_ميمبيرشيب_اناليسيس_OLD": "socialdataanalysis.clusteranalysis.cluster_membership_analysis_OLD",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_كمينس_كلوستير_اناليسيس": "socialdataanalysis.clusteranalysis.kmeans_cluster_analysis",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_كومبار_نود_فاريابل": "socialdataanalysis.clusteranalysis.compare_node_variable",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_هيرارتشي_بوس": "socialdataanalysis.clusteranalysis.hierarchy_pos",
    "سوسيالداتاناليسيس_كلوستيراناليسيس_هيرارتشيكال_كلوستيرينج_اناليسيس": "socialdataanalysis.clusteranalysis.hierarchical_clustering_analysis",
    "سوسيالداتاناليسيس_لوجيستيكريجريسيون_أضف_بريديكتيد_بروبابيليتيس_اند_سي": "socialdataanalysis.logisticregression.add_predicted_probabilities_and_ci",
    "سوسيالداتاناليسيس_لوجيستيكريجريسيون_اناليز_موديل_ينفلوينك": "socialdataanalysis.logisticregression.analyze_model_influence",
    "سوسيالداتاناليسيس_لوجيستيكريجريسيون_اوك_بيرفورمانك_كومباريسون": "socialdataanalysis.logisticregression.auc_performance_comparison",
    "سوسيالداتاناليسيس_لوجيستيكريجريسيون_اوك_روك_تابل": "socialdataanalysis.logisticregression.auc_roc_table",
    "سوسيالداتاناليسيس_لوجيستيكريجريسيون_بريديكت_سبيسيفيك_ينستانك": "socialdataanalysis.logisticregression.predict_specific_instance",
    "سوسيالداتاناليسيس_لوجيستيكريجريسيون_بلوت_بريديكتيد_بروبابيليتيس": "socialdataanalysis.logisticregression.plot_predicted_probabilities",
    "سوسيالداتاناليسيس_لوجيستيكريجريسيون_بلوت_روك_كورف_ويث_بيست_ثريشولد": "socialdataanalysis.logisticregression.plot_roc_curve_with_best_threshold",
    "سوسيالداتاناليسيس_لوجيستيكريجريسيون_بلوت_لوجيتس": "socialdataanalysis.logisticregression.plot_logits",
    "سوسيالداتاناليسيس_لوجيستيكريجريسيون_بلوت_ودس_راتيو_ينكريمينتس": "socialdataanalysis.logisticregression.plot_odds_ratio_increments",
    "سوسيالداتاناليسيس_لوجيستيكريجريسيون_بويلد_فورمولا": "socialdataanalysis.logisticregression.build_formula",
    "سوسيالداتاناليسيس_لوجيستيكريجريسيون_جودنيس_من_فيت": "socialdataanalysis.logisticregression.goodness_of_fit",
    "سوسيالداتاناليسيس_لوجيستيكريجريسيون_جينيرات_تيرمس": "socialdataanalysis.logisticregression.generate_terms",
    "سوسيالداتاناليسيس_لوجيستيكريجريسيون_ستيبويس_سيليكتيون": "socialdataanalysis.logisticregression.stepwise_selection",
    "سوسيالداتاناليسيس_لوجيستيكريجريسيون_فيت_موديل": "socialdataanalysis.logisticregression.fit_model",
    "سوسيالداتاناليسيس_لوجيستيكريجريسيون_قسّم_داتاسيت": "socialdataanalysis.logisticregression.split_dataset",
    "سوسيالداتاناليسيس_لوجيستيكريجريسيون_كلاسيفيكاتيون_ريبورت": "socialdataanalysis.logisticregression.classification_report",
    "سوسيالداتاناليسيس_لوجيستيكريجريسيون_كونفيرتير_كاتيجوريا_باسيلين": "socialdataanalysis.logisticregression.converter_categoria_baseline",
    "سوسيالداتاناليسيس_لوجيستيكريجريسيون_لوجيستيك_ريجريسيون_اناليسيس": "socialdataanalysis.logisticregression.logistic_regression_analysis",
    "سوسيالداتاناليسيس_لوجيستيكريجريسيون_لوجيستيك_ريجريسيون_ودس_سوماري": "socialdataanalysis.logisticregression.logistic_regression_odds_summary",
    "سوسيالداتاناليسيس_يكسبلوراتوريداتاناليسيس_بلوت_بروفيل": "socialdataanalysis.exploratorydataanalysis.plot_profile",
    "سوسيالداتاناليسيس_يكسبلوراتوريداتاناليسيس_بلوت_بوكسبلوت": "socialdataanalysis.exploratorydataanalysis.plot_boxplot",
    "سوسيالداتاناليسيس_يكسبلوراتوريداتاناليسيس_بلوت_سكاتير": "socialdataanalysis.exploratorydataanalysis.plot_scatter",
    "سوسيالداتاناليسيس_يكسبلوراتوريداتاناليسيس_جيرار_تابيلا_فريكوينسياس": "socialdataanalysis.exploratorydataanalysis.gerar_tabela_frequencias",
    "سوسيالداتاناليسيس_يكسبلوراتوريداتاناليسيس_جيرار_تابيلا_فريكوينسياس_OLD": "socialdataanalysis.exploratorydataanalysis.gerar_tabela_frequencias_OLD",
    "سوسيالداتاناليسيس_يكسبلوراتوريداتاناليسيس_جيرار_تابيلا_نورماليداد": "socialdataanalysis.exploratorydataanalysis.gerar_tabela_normalidade",
    "سوسيالداتاناليسيس_يكسبلوراتوريداتاناليسيس_جيرار_تابيلا_يستاتيستيكاس_ديسكريتيفاس": "socialdataanalysis.exploratorydataanalysis.gerar_tabela_estatisticas_descritivas",
    "سوسيالداتاناليسيس_يكسبلوراتوريداتاناليسيس_جيرار_تابيلا_يستاتيستيكاس_ديسكريتيفاس_OLD": "socialdataanalysis.exploratorydataanalysis.gerar_tabela_estatisticas_descritivas_OLD",
    "سوسيالداتاناليسيس_يكسبلوراتوريداتاناليسيس_ديسبلي_كوريلاتيون_ماتريكس": "socialdataanalysis.exploratorydataanalysis.display_correlation_matrix",
    "سوسيالداتاناليسيس_يكسبلوراتوريداتاناليسيس_كاسوس_مينوريس_ديسفيوس_بادراو": "socialdataanalysis.exploratorydataanalysis.casos_menores_desvios_padrao",
    "سوسيالداتاناليسيس_يكسبلوراتوريفاكتوراناليسيس_اناليسار_كونسيستينسيا_ينتيرنا": "socialdataanalysis.exploratoryfactoranalysis.analisar_consistencia_interna",
    "سوسيالداتاناليسيس_يكسبلوراتوريفاكتوراناليسيس_ديسبلي_اند_ستور_كومبونينت_ماتريسيس_OLD": "socialdataanalysis.exploratoryfactoranalysis.display_and_store_component_matrices_OLD",
    "سوسيالداتاناليسيس_يكسبلوراتوريفاكتوراناليسيس_ديسبلي_روتاتيد_كومبونينت_ماتريكس": "socialdataanalysis.exploratoryfactoranalysis.display_rotated_component_matrix",
    "سوسيالداتاناليسيس_يكسبلوراتوريفاكتوراناليسيس_ديسبلي_كمو_بارتليت_ريسولتس": "socialdataanalysis.exploratoryfactoranalysis.display_kmo_bartlett_results",
    "سوسيالداتاناليسيس_يكسبلوراتوريفاكتوراناليسيس_ديسبلي_كومبونينت_ماتريكس": "socialdataanalysis.exploratoryfactoranalysis.display_component_matrix",
    "سوسيالداتاناليسيس_يكسبلوراتوريفاكتوراناليسيس_ديسبلي_كوموناليتي_اند_كومبونينت_ماتريكس_OLD": "socialdataanalysis.exploratoryfactoranalysis.display_communality_and_component_matrix_OLD",
    "سوسيالداتاناليسيس_يكسبلوراتوريفاكتوراناليسيس_ديسبلي_كوموناليتي_ماتريكس": "socialdataanalysis.exploratoryfactoranalysis.display_communality_matrix",
    "سوسيالداتاناليسيس_يكسبلوراتوريفاكتوراناليسيس_ديسبلي_يجينفالويس_اند_فاريانك_يكسبلينيد": "socialdataanalysis.exploratoryfactoranalysis.display_eigenvalues_and_variance_explained",
    "سوسيالداتاناليسيس_يكسبلوراتوريفاكتوراناليسيس_ستور_اند_ديسبلي_عامل_سكور_كويفيسينت_ماتريكس": "socialdataanalysis.exploratoryfactoranalysis.store_and_display_factor_score_coefficient_matrix",
    "سوسيالداتاناليسيس_يكسبلوراتوريفاكتوراناليسيس_كالكولات_ريبرودوسيد_كوريلاتيونس_اند_فيت_ينديسيس_OLD": "socialdataanalysis.exploratoryfactoranalysis.calculate_reproduced_correlations_and_fit_indices_OLD",
    "سوسيالداتاناليسيس_يكسبلوراتوريفاكتوراناليسيس_كالكولات_فيت_ينديسيس": "socialdataanalysis.exploratoryfactoranalysis.calculate_fit_indices",
    "سوسيالداتاناليسيس_يكسبلوراتوريفاكتوراناليسيس_كالكولات_وبسيرفيد_ريبرودوسيد_كوريلاتيونس": "socialdataanalysis.exploratoryfactoranalysis.calculate_observed_reproduced_correlations",
    "سوسيالداتاناليسيس_يكسبلوراتوريفاكتوراناليسيس_كالكولات_وبسيرفيد_ريبرودوسيد_كوريلاتيونس_OLD": "socialdataanalysis.exploratoryfactoranalysis.calculate_observed_reproduced_correlations_OLD",
    "سوسيالداتاناليسيس_يكسبلوراتوريفاكتوراناليسيس_كالكولات_وبسيرفيد_ريبرودوسيد_كوريلاتيونس_نودياجنالريسيدوال": "socialdataanalysis.exploratoryfactoranalysis.calculate_observed_reproduced_correlations_nodiagnalresidual",
    "سوسيالداتاناليسيس_يكسبلوراتوريفاكتوراناليسيس_كالكولات_يك": "socialdataanalysis.exploratoryfactoranalysis.calculate_icc",
}

SOCIALDATAANALYSIS_CONSTS = {
}

IMPORT_MODULES = ['socialdataanalysis', 'socialdataanalysis.association', 'socialdataanalysis.clusteranalysis', 'socialdataanalysis.dataacquisition', 'socialdataanalysis.datamissingtreatment', 'socialdataanalysis.datapreprocessing', 'socialdataanalysis.exploratorydataanalysis', 'socialdataanalysis.exploratoryfactoranalysis', 'socialdataanalysis.logisticregression']
IMPORT_CHECK = r"(?<![\w.])(?:socialdataanalysis)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SOCIALDATAANALYSIS_HELP = [
    "# socialdataanalysis - مكتبة socialdataanalysis للغة APL",
]

_SOCIALDATAANALYSIS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _socialdataanalysis_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SOCIALDATAANALYSIS_CONSTS:
        return SOCIALDATAANALYSIS_CONSTS[word]
    if word in SOCIALDATAANALYSIS_FUNCS:
        return SOCIALDATAANALYSIS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SOCIALDATAANALYSIS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SOCIALDATAANALYSIS_TOKEN.sub(_socialdataanalysis_replace, text)
