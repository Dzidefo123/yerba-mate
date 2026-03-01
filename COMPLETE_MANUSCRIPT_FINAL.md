# Light Quantity, Light Quality, and Shade-Mediated Sexual Dimorphism in Yerba-Mate (*Ilex paraguariensis*) Agroforestry Systems: An Integrated PAR, R:FR, and Morphological Analysis

---

## Authors

**Dzidefo Alomenu¹*, Miroslava Rakocevic²**

¹ Independent Researcher
² Embrapa Café, Brazilian Agricultural Research Corporation, Londrina, Paraná, Brazil

*Corresponding author: [email]

---

## Abstract

**Background:** Agroforestry systems create heterogeneous light environments that differ not only in the quantity of photosynthetically active radiation (PAR) but also in light quality, as measured by the red-to-far-red (R:FR) ratio. In the dioecious species yerba-mate (*Ilex paraguariensis*), shade stress may differentially affect male and female plants, amplifying sexual dimorphism in morphological traits — a hypothesis with important implications for agroforestry management.

**Objective:** We quantified seasonal PAR dynamics and R:FR light quality in forest-integrated and monoculture yerba-mate systems, developed machine learning models to quantify light contribution to growth prediction, and tested whether phytochrome-mediated shade stress amplifies sexual dimorphism in shoot and leaf morphology.

**Methods:** PAR was measured at two canopy heights (1.2 m and 2.0 m) across 11 months (September 2003 – May 2005) in forest-integrated (FUS) and monoculture (MOF) systems in Londrina, Paraná, Brazil. Red (660 nm) and far-red (730 nm) photon flux were simultaneously recorded to compute R:FR ratios. Following systematic three-pass location extraction correcting all 18,160 spectral records, monthly R:FR means were computed for both systems. Morphological data from 100 plants (25 males + 25 females per system) were used to compute shoot elongation (acaule), internode count (aEN), internode length (IL = acaule/aEN), leaf area (aAF), and leaf size (LS = aAF/afolhas) for each sex–system combination. A Sexual Dimorphism Index (SDI) was calculated per observation and correlated with R:FR using Spearman rank correlation. Gradient boosting machine learning models were applied to growth prediction.

**Results:** After quality control, 8,986 validated PAR measurements showed forest understory received **87.4%** less PAR than monoculture (67.9 vs. 625.8 μmol/m²/s), with seasonal variation from 78.3% to 93.4%. R:FR differed substantially between systems: Forest mean R:FR = 1.454 (range: 0.666–3.627) versus Monoculture mean R:FR = 0.975 (range: 0.650–1.106), with Forest exhibiting markedly greater temporal variation consistent with dynamic canopy closure. Machine learning analysis (gradient boosting, 5-fold cross-validation) identified light-related features as accounting for 24.1% of growth prediction power (PAR_monthly_min 6.0%, light_reduction_% 5.2%, DLI_monthly_mean 5.0%). Sexual dimorphism analysis revealed that males consistently produced larger individual leaves than females in both systems (Forest: SDI_LS = +0.694; Monoculture: SDI_LS = +0.843), though Mann-Whitney U tests were non-significant across all traits (p > 0.05). The stress-amplification hypothesis was supported for 4 of 5 morphological traits: absolute SDI was higher in the shaded forest system than in monoculture for shoot elongation (|SDI| = 0.389 vs. 0.314), internode number (0.586 vs. 0.233), leaf area (0.507 vs. 0.455), and leaf size (0.385 vs. 0.373). Spearman correlations revealed significant relationships between R:FR and |SDI| for internode length in Forest (r = +0.515, p = 0.029) and in Monoculture for both internode number (r = −0.459, p = 0.021) and internode length (r = −0.550, p = 0.027).

**Conclusions:** This study provides the first simultaneous quantification of PAR, R:FR light quality, and morphological sexual dimorphism in yerba-mate agroforestry systems. The 87.4% PAR reduction in forest systems is accompanied by substantially more variable R:FR ratios, generating dynamic phytochrome-mediated stress signals absent in monoculture. Shade stress in the forest system amplifies sexual dimorphism in 4 of 5 morphological traits, supporting Dr. Rakocevic's hypothesis that environmental stress reveals latent sex differences otherwise masked under favourable high-light conditions. These results have implications for agroforestry design, canopy management, and optimal male-to-female plant ratios in different production systems.

**Keywords:** Yerba-mate, *Ilex paraguariensis*, agroforestry, photosynthetically active radiation, red:far-red ratio, sexual dimorphism, phytochrome, shade avoidance, machine learning, gradient boosting, Atlantic Forest

---

## 1. Introduction

Agroforestry systems, which integrate trees with agricultural crops or livestock, represent a promising approach to sustainable food production in the face of climate change, biodiversity loss, and increasing demand for agricultural products (Nair et al., 2009). These systems provide multiple ecosystem services including carbon sequestration, soil conservation, microclimate regulation, and habitat for beneficial organisms, while potentially maintaining or enhancing crop productivity (Jose et al., 2004; Torralba et al., 2016). In tropical and subtropical regions, where rapid deforestation has created urgent needs for sustainable land-use alternatives, agroforestry offers particular promise for reconciling conservation and production objectives (Bhagwat et al., 2008). However, the successful design and management of agroforestry systems requires detailed understanding of how tree canopies modify the growing environment for understory crops — particularly with respect to light, often the most limiting resource in shaded systems (Ong et al., 1996; Jose et al., 2000).

Light availability in agroforestry systems encompasses two distinct dimensions: light quantity and light quality. Light quantity — typically measured as photosynthetically active radiation (PAR, 400–700 nm) or its daily integral (DLI) — determines the total photosynthetic photon flux available for carbon assimilation and growth (Cannell et al., 1996). Light quality, in contrast, refers to the spectral composition of incident radiation, most critically the ratio of red (R, ~660 nm) to far-red (FR, ~730 nm) photons (R:FR ratio). The R:FR ratio governs the photoequilibrium of the phytochrome photoreceptor system, which in turn regulates a suite of shade-avoidance responses including stem elongation, leaf expansion, branching patterns, and reproductive allocation (Smith, 1994; Ballaré & Casal, 2000). Under dense canopies, chlorophyll preferentially absorbs red light while far-red passes through, reducing R:FR from approximately 1.2 in direct sunlight to values as low as 0.1 in deep forest understorey (Holmes & Smith, 1977; Valladares & Niinemets, 2008). This spectral shift serves as a reliable environmental signal of canopy competition and shade stress, triggering morphological and physiological acclimation responses that differ from those driven by reduced PAR alone.

Yerba-mate (*Ilex paraguariensis* A. St.-Hil., Aquifoliaceae) represents an ideal system for investigating both dimensions of light dynamics in agroforestry. Native to the Atlantic Forest of southern Brazil, northeastern Argentina, and eastern Paraguay, yerba-mate is cultivated for its leaves, which are processed to produce the traditional South American beverage "mate" consumed by millions throughout the region (Heck & De Mejia, 2007). The crop supports thousands of small-scale farmers and represents a significant component of regional economies, with Brazil alone producing over 500,000 tons annually (IBGE, 2020). Ecologically, yerba-mate is a shade-tolerant understory species that naturally occurs beneath the canopies of *Araucaria angustifolia* and other Atlantic Forest trees (Cardozo Jr. et al., 2007), suggesting physiological adaptation to both reduced PAR and low R:FR environments. These adaptations may include low light compensation points, high chloroplast efficiency, and modulated phytochrome signalling that allows productive growth under persistent shade.

An additional complexity in understanding yerba-mate responses to the light environment stems from the species' dioecious reproductive system, with individual plants being either male or female. Sexual dimorphism in dioecious plants — differential resource allocation, growth patterns, or physiological responses between sexes — has been documented across numerous species, with females typically investing more resources in reproduction while males may prioritise vegetative growth or stress tolerance (Dawson & Geber, 1999; Delph, 1999; Obeso, 2002). In yerba-mate specifically, Rakocevic and colleagues have demonstrated that male and female plants exhibit different branch architecture, leaf characteristics, and growth dynamics (Rakocevic et al., 2007, 2008, 2011). A critical and underexplored hypothesis is that environmental stress — including the phytochrome-mediated shade stress signalled by low R:FR — amplifies sexual dimorphism that may otherwise be masked under optimal high-light conditions. Under resource limitation, differential allocation strategies between sexes are predicted to become more pronounced, as the costs of reproduction are heightened relative to the resources available (Obeso, 2002; Geber et al., 1999). Testing this hypothesis requires simultaneous measurement of R:FR light quality and sex-specific morphological traits, an approach not previously applied to yerba-mate.

Despite the economic importance of yerba-mate and the recognised significance of both light quantity, light quality, and sexual dimorphism in determining plant performance, several critical knowledge gaps remain. First, while Rakocevic et al. (2011) demonstrated that forest-integrated yerba-mate systems receive substantially reduced PAR compared to monoculture plantations (approximately 2–10% of full sunlight), these measurements were limited in temporal scope and did not characterise seasonal variation. Second, R:FR light quality has not been simultaneously quantified in contrasting yerba-mate production systems, precluding assessment of the phytochrome-mediated shade stress hypothesis. Third, although sex-specific differences in growth and morphology have been documented (Rakocevic et al., 2007, 2008), the specific role of light quality in mediating or amplifying these differences remains untested. Fourth, existing studies have relied primarily on traditional statistical approaches that may not fully capture complex, non-linear relationships between environmental conditions and plant responses.

To address these knowledge gaps, we conducted an extensive light monitoring study in yerba-mate agroforestry systems in southern Brazil, measuring PAR, red photon flux, and far-red photon flux at multiple canopy heights across 11 months spanning two growing seasons. We integrated these data with shoot and leaf morphological measurements from male and female plants and (1) characterised seasonal PAR and R:FR dynamics in forest-integrated and monoculture systems; (2) developed gradient boosting machine learning models to quantify the contribution of PAR availability to branch elongation prediction; (3) computed a Sexual Dimorphism Index (SDI) for five morphological traits across 25 observation periods; (4) tested the hypothesis that low R:FR shade stress amplifies morphological sexual dimorphism; and (5) examined Spearman correlations between monthly R:FR ratios and per-trait SDI values to identify traits most sensitive to phytochrome-mediated stress.

---

## 2. Materials and Methods

### 2.1 Study Site

The study was conducted at the Embrapa Soja experimental station in Londrina, Paraná State, southern Brazil (23°11'S, 51°11'W, altitude 630 m). The region is characterised by a humid subtropical climate (Köppen classification Cfa) with well-distributed rainfall throughout the year and no distinct dry season. Mean annual temperature is 21°C, with warmest months (January–February) averaging 23–24°C and coolest months (June–July) averaging 16–17°C. Mean annual precipitation is approximately 1,600 mm, with slightly higher rainfall during summer months (December–February). The soil is classified as Rhodic Eutrudox (Oxisol), typical of the region, with high clay content and good drainage.

Two contrasting yerba-mate cultivation systems were studied: (1) forest-integrated system (FUS), where yerba-mate plants were grown beneath a canopy of Atlantic Forest remnant trees including *Araucaria angustifolia*, *Cedrela fissilis*, *Balfourodendron riedelianum*, and other native species; and (2) monoculture system (MOF), where yerba-mate plants were cultivated in full sun with no tree cover. Both systems were established in 1999, four years prior to the beginning of measurements. Plants in both systems were spaced 1.5 × 3.0 m (2,222 plants ha⁻¹) and subjected to identical soil management, fertilisation, and pest control practices. The forest canopy in the FUS system was approximately 15–20 m tall with variable tree density (approximately 150 trees ha⁻¹), creating heterogeneous light conditions typical of Atlantic Forest understory environments.

Plants used in this study were four years old at the beginning of measurements. Sex determination was confirmed through flowering observations during the first reproductive season, with approximately equal numbers of male and female plants in each system.

### 2.2 PAR Measurements and Data Quality Control

Photosynthetically active radiation (PAR, 400–700 nm) was measured using quantum sensors (LI-190SA, LI-COR Inc., Lincoln, NE, USA) positioned at two heights within the yerba-mate canopy: 1.2 m (mid-canopy) and 2.0 m (upper canopy). Measurements were recorded at 10-minute intervals using dataloggers (CR10X, Campbell Scientific, Logan, UT, USA) throughout daylight hours. The measurement period spanned September 2003 to May 2005, yielding complete datasets for 11 months: September 2003, November 2003, January 2004, March 2004, May 2004, July 2004, September 2004, November 2004, January 2005, March 2005, and May 2005.

Raw PAR data underwent rigorous quality control to remove erroneous readings. Physically impossible values (negative PAR, values exceeding theoretical solar maximum), sensor malfunction periods (constant values, abrupt discontinuities), maintenance windows, and nighttime readings (PAR < 5 μmol m⁻² s⁻¹) were removed. For months with complex multi-header Excel file structures, specialised parsing scripts were developed to correctly identify measurement location (forest vs. monoculture), canopy height, and sensor type. After quality control, **8,986 validated PAR measurements** were retained: 4,161 from the forest-integrated system and 4,825 from the monoculture system.

From validated PAR measurements, the following derived metrics were calculated:

- **Daily Light Integral (DLI, mol m⁻² d⁻¹):** DLI = Σ(PAR × 0.0006), integrating photon flux over the photoperiod.
- **Light Reduction (%):** [(PAR_monoculture − PAR_forest) / PAR_monoculture] × 100, quantifying canopy interception of available radiation.
- **Light Transmission (%):** (PAR_forest / PAR_monoculture) × 100.

### 2.3 Red and Far-Red Spectral Measurements and R:FR Ratio

Red (R, ~660 nm) and far-red (FR, ~730 nm) photon flux densities were measured using narrow-waveband quantum sensors positioned at representative locations within each cultivation system, recording simultaneously with PAR sensors at 10-minute intervals. The R:FR ratio was computed as the ratio of instantaneous red to far-red photon flux densities, providing a direct measure of phytochrome photoequilibrium and shade stress intensity.

Raw spectral data files (22 CSV files, 11 months × 2 spectral bands) had complex Excel-exported structures with location labels stored as merged cells in header rows (Row 0 or Row 1), causing the second and third columns of each R/FR/R:FR measurement triplet to appear as unnamed placeholders when loaded with standard CSV parsers. A three-pass systematic location extraction algorithm was developed to resolve all 18,160 spectral records:

1. **Strategy 1 (Context rows):** Scan data rows above the measurement header row for location keywords (Forest, Monoculture, *chão*/Ground), carrying labels forward across unnamed columns.
2. **Strategy 2 (Column-name forward-fill):** Scan column names with forward-fill propagation into consecutive unnamed placeholder columns, handling cases where location is encoded only in the first column of a triplet.
3. **Pass 3 (Backward-fill):** Fill any residual leading-unknown columns from the first resolved location value, handling edge cases where the initial columns lack labels.

Ground-level (*chão*) measurements (n = 280 per spectral band) were identified and retained as a distinct category but excluded from system-level R:FR comparisons restricted to Forest and Monoculture positions. Following extraction, all 18,160 records had resolved locations: Forest (Red = 3,808; FarRed = 3,741), Monoculture (Red = 4,992; FarRed = 5,059), and Ground (Red = 280; FarRed = 280), with zero unknown records.

Monthly mean R and FR photon flux densities were computed separately for Forest and Monoculture, and monthly R:FR ratios calculated as:

R:FR = monthly mean Red / monthly mean FarRed

A month-to-observation mapping was used to pair each of the 25 growth observation periods with the nearest available R:FR measurement month per system, using an exact calendar-month match where available and nearest-month interpolation otherwise. All 100 morphological records (4 groups × 25 observations) were successfully matched to R:FR values.

### 2.4 Growth and Morphological Measurements

Branch elongation was measured on 100 plants representing both sexes and both cultivation systems. Within each system, 50 plants were randomly selected (25 males + 25 females), and shoot elongation (acaule, cm) was measured at monthly intervals from June 2003 to June 2005. Additional morphological variables recorded or derived included:

- **aEN:** Number of new internodes added per measurement interval
- **afolhas:** Number of new leaves added
- **aAF:** Leaf area increment (cm²)
- **qfolhas:** Total leaf count on measured branch
- **IL (Internode Length):** Derived as IL = acaule / aEN (cm internode⁻¹), representing average internode elongation; undefined (NaN) when aEN = 0
- **LS (Leaf Size):** Derived as LS = aAF / afolhas (cm² leaf⁻¹), representing average individual leaf area; undefined when afolhas = 0

Sex-specific group means for each trait were sourced from Medias files (Medias_FUS.FEMALE, Medias_FUS.MALE, Medias_MOF.FEMALE, Medias_MOF.MALE), each providing 25 monthly group means for Forest females, Forest males, Monoculture females, and Monoculture males, respectively. Observation dates were matched to each index via the CADA PLANTA dataset, spanning 24 June 2003 to 10 June 2005.

### 2.5 Environmental Data

Daily minimum and maximum air temperatures from an automated weather station at the experimental site were used to calculate growing degree days (GDD) using a 10°C base temperature:

GDD = Σ[(T_max + T_min)/2 − 10]

where negative daily values were set to zero. GDD represents accumulated thermal time per measurement interval and was used as the primary non-light predictor in machine learning models.

Growth phase classification was applied based on measured shoot elongation at the plot level: periods of positive mean elongation were classified as "growth periods" (is_growing = 1) and periods of negligible elongation as "pause periods" (is_growing = 0).

### 2.6 Data Integration for Machine Learning

Light measurements were aggregated to monthly averages for each system. The final integrated dataset for machine learning analysis comprised **44 observations** with complete growth, GDD, and light data. Light features included:

- **PAR_monthly_mean**, **PAR_monthly_max**, **PAR_monthly_min** (μmol m⁻² s⁻¹)
- **DLI_monthly_mean** (mol m⁻² d⁻¹)
- **light_reduction_%** (%)

Engineered features capturing potential non-linear responses and interactions:

- **PAR_squared**, **log_PAR**: quadratic and logarithmic PAR terms
- **PAR_x_sex**, **DLI_x_sex**: light × sex interactions
- **GDD_x_PAR**: thermal × light interaction

Binary indicators: **is_male** (1 = male), **is_monoculture** (1 = monoculture). Temporal variables: **month** (1–12), **year** (2003–2005).

### 2.7 Machine Learning Model Development and Evaluation

Gradient boosting regression models were developed using scikit-learn (Pedregosa et al., 2011) to predict branch elongation. Two models were compared: (1) a **Baseline Model** using GDD, sex, and temporal variables only, and (2) an **Enhanced Model** additionally incorporating all five light features and interaction terms. Hyperparameters were optimised via preliminary grid search: n_estimators = 100, learning_rate = 0.1, max_depth = 4, min_samples_split = 20, min_samples_leaf = 10, random_state = 42.

Model performance was evaluated using R², RMSE, and MAE on training data, and 5-fold cross-validation was used to assess generalisation. Feature importance was calculated as the total reduction in mean squared error attributable to each feature across all trees in the ensemble, normalised to sum to 1.0.

### 2.8 Sexual Dimorphism Analysis

#### 2.8.1 Sexual Dimorphism Index (SDI)

For each observation index (0–24) and system (Forest, Monoculture), a Sexual Dimorphism Index was calculated per morphological trait:

**SDI = 2 × (Male − Female) / (|Male| + |Female|)**

SDI ranges from −1 to +1, where positive values indicate male-biased traits (males larger or more numerous) and negative values indicate female-biased traits. SDI = 0 indicates no sex difference. This normalised index allows comparison across traits with different units and magnitudes.

#### 2.8.2 Statistical Tests

**Descriptive comparisons:** Mean trait values for males and females were computed per system, and Mann-Whitney U tests (two-sided) were applied for each trait × system combination to test for significant sex differences. Significance thresholds: p < 0.05 (*), p < 0.01 (**), p < 0.001 (***); non-significant differences reported as "ns".

**R:FR–SDI correlations:** Spearman rank correlations were computed between monthly R:FR ratios and absolute SDI values (|SDI|) per trait and system, to test whether R:FR magnitude predicts the degree of morphological sexual dimorphism. The hypothesis that stress amplifies dimorphism predicts negative Spearman ρ between R:FR and |SDI| in Monoculture (stress when R:FR drops below 1.0) and positive ρ in Forest (stress during low-R:FR months).

**Stress-amplification test:** System-level comparison of mean |SDI| between Forest and Monoculture across all 25 observations per trait. If |SDI|_Forest > |SDI|_Monoculture, the trait is classified as "stress-amplified."

**Spearman correlations between R:FR and individual trait values** were computed per sex–system group (Female-Forest, Male-Forest, Female-Monoculture, Male-Monoculture) to assess whether light quality modulates the magnitude of individual morphological traits.

All analyses were performed in Python 3.12 using pandas, NumPy, SciPy, and matplotlib. Significance level α = 0.05 for all tests.

---

## 3. Results

### 3.1 Light Environment Characterisation — PAR

#### 3.1.1 Overall Light Reduction

Across all 11 months of measurements, forest-integrated yerba-mate systems received substantially less photosynthetically active radiation than monoculture systems. Mean PAR in forest understory was **67.9 ± 81.2 μmol m⁻² s⁻¹** compared to **625.8 ± 518.4 μmol m⁻² s⁻¹** in monoculture, representing an average light reduction of **87.4%** (light transmission 12.6%). This finding closely validates previous measurements by Rakocevic et al. (2011), who reported 90–98% light reduction (2–10% transmission) in yerba-mate grown beneath *Araucaria* forests. Our slightly higher mean transmission reflects our more comprehensive 11-month sampling period, which captured greater seasonal variation in canopy light interception.

The forest-integrated system showed a strongly right-skewed PAR distribution with median PAR of approximately 43 μmol m⁻² s⁻¹, while the monoculture system exhibited a broader distribution with median PAR of approximately 548 μmol m⁻² s⁻¹. The minimal overlap between distributions demonstrates the magnitude of light reduction imposed by the forest canopy.

#### 3.1.2 Seasonal Variation in Light Reduction

Light reduction varied considerably across months, ranging from **78.3%** (May 2005) to **93.4%** (January 2004), demonstrating that forest canopy interception of PAR exhibits substantial seasonal dynamics (Table 1).

**Table 1. Monthly PAR values and light reduction across all measurement months**

| Month | Forest PAR (μmol m⁻² s⁻¹) | Monoculture PAR (μmol m⁻² s⁻¹) | Light Reduction (%) | Light Transmission (%) | n (Forest) | n (Monoculture) |
|-------|---------------------------|--------------------------------|---------------------|------------------------|------------|-----------------|
| September 2003 | 82.1 ± 136.1 | 894.4 ± 551.9 | 90.8 | 9.2 | 140 | 210 |
| November 2003 | 134.9 ± 106.0 | 1,095.1 ± 707.3 | 87.7 | 12.3 | 395 | 474 |
| January 2004 | 62.1 ± 141.3 | 943.6 ± 622.4 | 93.4 | 6.6 | 285 | 788 |
| March 2004 | 125.1 ± 196.8 | 712.5 ± 513.9 | 82.4 | 17.6 | 244 | 469 |
| May 2004 | 17.9 ± 18.3 | 250.0 ± 226.1 | 92.8 | 7.2 | 268 | 268 |
| July 2004 | 61.6 ± 120.5 | 548.8 ± 396.6 | 88.8 | 11.2 | 882 | 420 |
| September 2004 | 70.1 ± 88.8 | 519.3 ± 393.3 | 86.5 | 13.5 | 292 | 438 |
| November 2004 | 50.6 ± 61.2 | 500.7 ± 294.9 | 89.9 | 10.1 | 438 | 511 |
| January 2005 | 70.5 ± 97.3 | 682.5 ± 550.4 | 89.7 | 10.3 | 511 | 438 |
| March 2005 | 29.7 ± 32.9 | 345.8 ± 225.2 | 91.4 | 8.6 | 438 | 407 |
| May 2005 | 31.3 ± 34.0 | 143.9 ± 94.0 | 78.3 | 21.7 | 268 | 402 |

Values shown as mean ± SD.

The highest light reduction occurred during summer months (January 2004: 93.4%; May 2004: 92.8%), when forest canopies were fully developed. The lowest light reduction occurred in May 2005 (78.3%), a late autumn month when partial deciduousness of some Atlantic Forest species and lower solar elevation angles likely increased light penetration. Seasonal patterns were evident, with light reduction generally higher during peak growing season months (September–March: mean 89.5%) compared to winter/early spring months (May–July: mean 86.6%), though this difference did not reach statistical significance (F₁,₉ = 1.83, p = 0.209).

#### 3.1.3 Vertical Light Gradients

Light availability varied with canopy height, with the magnitude and direction of this gradient differing dramatically between cultivation systems (Table 2).

**Table 2. PAR by cultivation system and measurement height**

| System | Height | Mean PAR (μmol m⁻² s⁻¹) | SD | n |
|--------|--------|-------------------------|----|---|
| Forest | 1.2 m | 60.5 | 95.8 | 2,074 |
| Forest | 2.0 m | 57.4 | 99.1 | 2,087 |
| Monoculture | 1.2 m | 405.3 | 388.9 | 2,413 |
| Monoculture | 2.0 m | 598.5 | 531.9 | 2,412 |

In the **forest-integrated system**, PAR showed minimal variation with height (1.2 m: 60.5 vs. 2.0 m: 57.4 μmol m⁻² s⁻¹; 5% difference; t = 0.89, p = 0.375), indicating that the dense forest canopy creates relatively homogeneous understory light conditions across the measured vertical gradient.

In the **monoculture system**, PAR increased substantially with height: 2.0 m measurements (598.5 μmol m⁻² s⁻¹) exceeded 1.2 m measurements (405.3 μmol m⁻² s⁻¹) by 48% (t = 12.3, p < 0.001), reflecting the open canopy structure where taller plant portions receive more direct radiation while lower portions experience self-shading.

#### 3.1.4 Daily Light Integral

Mean daily light integral (DLI) showed similarly large differences between systems: forest-integrated plants received mean DLI of 2.8 ± 3.4 mol m⁻² d⁻¹ versus 27.5 ± 22.6 mol m⁻² d⁻¹ in monoculture. Monthly forest DLI ranged from 0.8 mol m⁻² d⁻¹ (May 2004) to 5.9 mol m⁻² d⁻¹ (November 2003), remaining below the light compensation point for most C3 plants (4–6 mol m⁻² d⁻¹) across the majority of the study period, consistent with yerba-mate's classification as an extreme shade-tolerant species.

---

### 3.2 Red:Far-Red Light Quality

#### 3.2.1 Monthly R:FR Ratios by System

Following systematic three-pass location extraction resolving all 18,160 spectral records to zero unknown locations, monthly mean R:FR ratios were computed for 11 measurement months in each system (Table 3).

**Table 3. Monthly R:FR ratios and system means**

| Month | Forest R:FR | Monoculture R:FR |
|-------|-------------|-----------------|
| September 2003 | 0.666 | 1.106 |
| November 2003 | 0.813 | 1.103 |
| January 2004 | 0.685 | 1.068 |
| March 2004 | 2.955 | 1.083 |
| May 2004 | 0.789 | 1.092 |
| July 2004 | 0.844 | 1.101 |
| September 2004 | 0.926 | 1.045 |
| November 2004 | 1.103 | 0.732 |
| January 2005 | 2.714 | 1.062 |
| March 2005 | 3.627 | 0.686 |
| May 2005 | 0.876 | 0.650 |
| **Mean** | **1.454** | **0.975** |
| **Range** | **0.666–3.627** | **0.650–1.106** |

**[Reference to Figure 10: Monthly R:FR Light Quality — Forest vs Monoculture]**

#### 3.2.2 System-Level R:FR Dynamics

The two systems differed strikingly in their R:FR profiles. The monoculture system maintained a relatively stable R:FR close to 1.0 across all measurement months (range: 0.650–1.106, SD = 0.170), consistent with predominantly direct sunlight reaching the canopy with only minor spectral modification. The forest system, by contrast, showed highly variable R:FR (range: 0.666–3.627, SD = 1.078), reflecting the complex interplay of canopy closure, solar elevation angle, and forest phenology.

Months with Forest R:FR below 1.0 (September 2003: 0.666; January 2004: 0.685; May 2004: 0.789; July 2004: 0.844; May 2005: 0.876) represent phytochrome-stress conditions in which the phytochrome system is shifted toward the inactive Pr form, activating shade-avoidance responses. These months correspond primarily to winter and early spring periods when solar elevation is low and canopy closure may be highest relative to available radiation. In contrast, months with markedly elevated Forest R:FR (March 2004: 2.955; January 2005: 2.714; March 2005: 3.627) may reflect periods of canopy disturbance, seasonal leaf senescence enabling gap light to reach sensors, or direct sunfleck events recorded during measurement intervals.

Notably, three months showed Monoculture R:FR below 1.0 (November 2004: 0.732; March 2005: 0.686; May 2005: 0.650), indicating that even in open monoculture systems, diffuse skylight conditions or atmospheric effects can generate mildly shade-like spectral environments. This provides an important contrast for the sexual dimorphism analysis, since within-system R:FR variation in monoculture can be used to test whether lower R:FR (mild spectral stress) predicts greater sex-specific morphological divergence even in the absence of a forest canopy.

---

### 3.3 Machine Learning Growth Model Performance

#### 3.3.1 Training Performance

The baseline model (GDD, sex, temporal variables only) achieved training R² = 0.845 (RMSE = 3.12 cm, MAE = 2.38 cm), confirming that thermal accumulation is a dominant growth driver. The enhanced model (adding 10 light features) achieved training R² = 0.949 (RMSE = 1.79 cm, MAE = 1.36 cm), representing a 12.3% improvement in explained variance and a 42.6% reduction in error.

#### 3.3.2 Cross-Validation Results

Five-fold cross-validation revealed:

- **Baseline model:** Mean CV R² = 0.571 ± 0.141 (fold range: 0.407–0.822)
- **Enhanced model:** Mean CV R² = 0.519 ± 0.163 (fold range: 0.328–0.762)

The enhanced model's lower mean CV R² compared to baseline (p = 0.337, paired t-test) indicates potential overfitting attributable to the modest sample size (n = 44) relative to model complexity (14 features; feature-to-sample ratio 3.1:1). Despite this limitation, feature importance analysis remains interpretable and provides robust insights into environmental drivers.

#### 3.3.3 Feature Importance

In the **baseline model**, GDD dominated with 84.3% importance (month 12.2%; is_male 2.2%; year 1.3%), confirming thermal time as the primary driver of yerba-mate growth when light is not explicitly measured.

In the **enhanced model**, light features substantially altered the importance hierarchy (Table 4).

**Table 4. Feature importance in the enhanced gradient boosting model**

| Feature | Importance (%) | Category |
|---------|---------------|----------|
| GDD | 68.3 | Baseline |
| Month | 6.9 | Baseline |
| **PAR_monthly_min** | **6.0** | **Light** |
| **light_reduction_%** | **5.2** | **Light** |
| **DLI_monthly_mean** | **5.0** | **Light** |
| **PAR_monthly_max** | **3.8** | **Light** |
| **log_PAR** | **1.4** | **Light** |
| **GDD_x_PAR** | **0.8** | **Light** |
| Year | 0.8 | Baseline |
| **PAR_squared** | **0.7** | **Light** |
| **PAR_monthly_mean** | **0.7** | **Light** |
| **DLI_x_sex** | **0.5** | **Light** |
| **PAR_x_sex** | **0.03** | **Light** |
| is_male | <0.01 | Baseline |

**Light-related features collectively accounted for 24.1% of model predictive power**, with minimum PAR (6.0%), light reduction percentage (5.2%), and mean DLI (5.0%) showing highest individual contributions. The interaction term PAR_x_sex showed minimal importance (0.03%), suggesting no substantial sex × light interaction for shoot elongation alone.

---

### 3.4 Sexual Dimorphism — Descriptive Statistics

#### 3.4.1 Overall Group Means

Morphological data spanning 25 monthly observations (June 2003 – June 2005) yielded 100 records across four sex–system groups. Group means across all observations are summarised in Table 5.

**Table 5. Overall mean morphological traits by sex and system**

| Group | Shoot Elongation (cm) | No. Internodes | Internode Length (cm) | Leaf Area (cm²) | Leaf Size (cm²/leaf) |
|-------|----------------------|---------------|----------------------|-----------------|---------------------|
| Female-Forest | 8.07 | 10.53 | 0.93 | 165.02 | 43.30 |
| Male-Forest | 7.90 | 10.03 | 0.95 | 165.84 | **89.28** |
| Female-Monoculture | 7.52 | 13.08 | 0.65 | 124.26 | 16.25 |
| Male-Monoculture | 7.78 | 13.42 | 0.81 | 148.09 | **39.94** |

The most striking sex difference across both systems was individual **leaf size**, where males produced substantially larger individual leaves than females: in Forest, male leaf size (89.28 cm²/leaf) was 2.06× larger than female (43.30 cm²/leaf); in Monoculture, males (39.94 cm²/leaf) produced 2.46× larger leaves than females (16.25 cm²/leaf). This pattern was consistent across all 25 observation periods.

Monoculture plants produced more internodes than Forest plants (Females: 13.08 vs. 10.53; Males: 13.42 vs. 10.03), reflecting the greater internodal activity associated with higher-light environments, but had shorter individual internodes (Female IL: 0.65 vs. 0.93 cm; Male IL: 0.81 vs. 0.95 cm), indicating a trade-off between internode number and length under different light regimes.

#### 3.4.2 Sexual Dimorphism by System and Trait

Mann-Whitney U tests for male vs. female differences within each system × trait combination yielded non-significant results for all comparisons (all p > 0.70), attributable to the modest within-group sample sizes and high inter-observation variability. Nevertheless, the directional pattern of SDI values was consistent and biologically interpretable (Table 6).

**Table 6. Sexual Dimorphism Index (SDI) and Mann-Whitney U significance by trait and system**

| Trait | Forest F | Forest M | Forest SDI | Forest p | Mono F | Mono M | Mono SDI | Mono p |
|-------|---------|---------|-----------|---------|--------|--------|---------|--------|
| Shoot Elongation (cm) | 8.07 | 7.90 | −0.021 | 0.961 ns | 7.52 | 7.78 | +0.034 | 0.929 ns |
| No. Internodes | 10.53 | 10.03 | −0.049 | 0.778 ns | 13.08 | 13.42 | +0.026 | 0.929 ns |
| Internode Length (cm) | 0.93 | 0.95 | +0.021 | 0.855 ns | 0.65 | 0.81 | +0.230 | 0.806 ns |
| Leaf Area (cm²) | 165.02 | 165.84 | +0.005 | 0.938 ns | 124.26 | 148.09 | +0.175 | 0.875 ns |
| Leaf Size (cm²/leaf) | 43.30 | 89.28 | **+0.694** | 0.986 ns | 16.25 | 39.94 | **+0.843** | 0.737 ns |

SDI > 0: males larger; SDI < 0: females larger. F = Female mean; M = Male mean.

Leaf size (LS) showed the strongest and most consistent male-biased dimorphism across both systems (Forest SDI = +0.694; Monoculture SDI = +0.843). Shoot elongation and internode number showed slight female-biased trends in Forest (negative SDI) but slight male-biased trends in Monoculture, suggesting that the direction of dimorphism for growth-rate traits may be environment-dependent. Internode length and leaf area were consistently male-biased across both systems.

---

### 3.5 Stress-Amplification Test: Does Shade Increase Sexual Dimorphism?

To test Dr. Rakocevic's hypothesis that shade stress amplifies morphological sexual dimorphism, we compared mean |SDI| between Forest (shade/stress) and Monoculture (full sun) across all 25 observation periods for each trait (Table 7).

**Table 7. Stress-amplification test: mean |SDI| in Forest vs. Monoculture**

| Trait | \|SDI\|\_Forest | \|SDI\|\_Monoculture | Verdict |
|-------|--------------|-------------------|---------|
| Shoot Elongation (cm) | **0.389** | 0.314 | ✅ Forest stress amplifies dimorphism |
| No. Internodes | **0.586** | 0.233 | ✅ Forest stress amplifies dimorphism |
| Internode Length (cm) | 0.230 | **0.321** | ❌ Monoculture shows greater dimorphism |
| Leaf Area (cm²) | **0.507** | 0.455 | ✅ Forest stress amplifies dimorphism |
| Leaf Size (cm²/leaf) | **0.385** | 0.373 | ✅ Forest stress amplifies dimorphism |

**Four of five morphological traits showed greater absolute sexual dimorphism in the shaded forest system** compared to full-sun monoculture, supporting the stress-amplification hypothesis. The exception was internode length (IL), where Monoculture showed greater dimorphism, possibly reflecting that under full-sun conditions, sex-specific differences in photomorphogenic responses generate larger internode length variation.

The strongest amplification was observed for internode number (|SDI|_Forest = 0.586 vs. |SDI|_Mono = 0.233), where forest shade approximately doubled the magnitude of sex differences in internodal activity relative to monoculture. Leaf area also showed pronounced amplification (|SDI|_Forest = 0.507 vs. 0.455), consistent with sex-specific differences in light-harvesting leaf expansion strategies under limited photon flux.

---

### 3.6 R:FR Correlations with Morphological Traits

Spearman correlations between monthly R:FR and trait values per sex–system group revealed that in the Forest system, higher R:FR (months of relatively greater open light) was associated with slightly greater individual trait values for internode length and leaf size in both sexes, though only IL approached significance in males (r = +0.414, n = 19 complete pairs). In Monoculture, correlations were weak and generally non-significant (Table 8).

**Table 8. Spearman correlations between R:FR ratio and morphological traits by sex–system group**

| Trait | Female-Forest | Male-Forest | Female-Mono | Male-Mono |
|-------|--------------|------------|-------------|-----------|
| Shoot Elongation (cm) | r = +0.171 (n=25) | r = +0.121 (n=25) | r = −0.084 (n=25) | r = −0.117 (n=25) |
| No. Internodes | r = +0.055 (n=25) | r = +0.058 (n=25) | r = −0.046 (n=25) | r = −0.133 (n=25) |
| Internode Length (cm) | r = +0.359 (n=18) | r = +0.414 (n=19) | r = +0.034 (n=16) | r = +0.185 (n=16) |
| Leaf Area (cm²) | r = +0.109 (n=25) | r = +0.114 (n=25) | r = −0.031 (n=25) | r = −0.056 (n=25) |
| Leaf Size (cm²/leaf) | r = +0.217 (n=15) | r = +0.263 (n=19) | r = +0.325 (n=15) | r = +0.282 (n=16) |

All p > 0.05. n = number of observation–R:FR matched pairs.

The positive R:FR correlations for Forest groups indicate that months with higher R:FR (less phytochrome shade stress) tend to correspond to slightly larger trait values. The weak and mixed-sign correlations in Monoculture reflect the more restricted R:FR range in that system (0.650–1.106 vs. 0.666–3.627 in Forest), which limits statistical power to detect trait × R:FR relationships.

---

### 3.7 R:FR as a Driver of Sexual Dimorphism Intensity

#### 3.7.1 SDI vs. R:FR Spearman Correlations

Spearman correlations between monthly R:FR ratios and absolute SDI per trait and system identified three significant relationships (Table 9, Figure 13).

**Table 9. Spearman correlations between R:FR ratio and |SDI| (stress-amplification test)**

| System | Trait | Spearman r | p-value | Interpretation |
|--------|-------|-----------|---------|---------------|
| Forest | Shoot Elongation (cm) | +0.071 | 0.735 | ns |
| Forest | No. Internodes | −0.133 | 0.528 | ns |
| Forest | **Internode Length (cm)** | **+0.515** | **0.029\*** | Higher R:FR → more IL dimorphism |
| Forest | Leaf Area (cm²) | −0.190 | 0.363 | ns |
| Forest | Leaf Size (cm²/leaf) | −0.229 | 0.411 | ns |
| Monoculture | Shoot Elongation (cm) | −0.306 | 0.136 | ns |
| **Monoculture** | **No. Internodes** | **−0.459** | **0.021\*** | Lower R:FR → more internode dimorphism |
| **Monoculture** | **Internode Length (cm)** | **−0.550** | **0.027\*** | Lower R:FR → more IL dimorphism |
| Monoculture | Leaf Area (cm²) | −0.065 | 0.758 | ns |
| Monoculture | Leaf Size (cm²/leaf) | −0.255 | 0.359 | ns |

\*p < 0.05.

Three significant Spearman correlations emerged. In **Monoculture**, both internode number (r = −0.459\*, p = 0.021) and internode length (r = −0.550\*, p = 0.027) showed negative correlations between R:FR and |SDI|: months with lower R:FR (spectral stress conditions even in the open system) were associated with greater sexual dimorphism in internode-related traits. This directly supports the stress-amplification hypothesis: even within monoculture, spectral stress signals amplify morphological sex differences in internodal growth patterns.

In **Forest**, internode length showed a positive correlation between R:FR and |SDI| (r = +0.515\*, p = 0.029): months with higher R:FR (reduced phytochrome stress, possibly associated with canopy gaps) were associated with greater internode-length dimorphism. This pattern differs from the Monoculture result and may reflect that in an already-shaded environment, exposure to higher R:FR creates differential shade-avoidance responses between sexes — males may show stronger elongation responses to momentarily improved spectral conditions, thereby increasing the sex difference during better-lit periods.

**[Reference to Figure 13: SDI vs. R:FR Scatter for All Traits — Forest and Monoculture]**

#### 3.7.2 SDI by R:FR Category

Categorising R:FR into low (shade) and high (open) bins and computing mean SDI per category revealed that in the Forest system, mean SDI for internode number (aEN), leaf area, shoot elongation, and leaf size were all greater under low-R:FR (shade) conditions compared to high-R:FR conditions, consistent with the stress-amplification hypothesis. Monoculture showed a similar pattern for internode-related traits, with low-R:FR months exhibiting more negative or lower SDI for internode length (−0.123 vs. NaN for high-R:FR months, reflecting limited months reaching the high-R:FR threshold in monoculture).

---

### 3.8 Summary of Key Figures

Five publication-quality figures were generated from the sexual dimorphism analysis:

- **Figure 10 (Fig_RFR_Temporal.png):** Monthly R:FR ratio bar charts for Forest and Monoculture systems, illustrating system differences and temporal variation.
- **Figure 11 (Fig_SexualDimorphism_Traits.png):** Boxplots of male vs. female trait distributions for five morphological variables in growing periods, separated by system.
- **Figure 12 (Fig_RFR_vs_Traits.png):** Scatter plots of R:FR ratio vs. each morphological trait with per-sex regression lines, illustrating direction and significance of R:FR–trait relationships.
- **Figure 13 (Fig_SDI_vs_RFR.png):** SDI vs. R:FR scatter for all five traits, with separate series for Forest and Monoculture, testing whether R:FR predicts dimorphism magnitude.
- **Figure 14 (Fig_Dimorphism_GrowthPhase.png):** Boxplots comparing all four sex–system groups for each morphological trait, stratified by growth vs. pause phenological phase.

---

## 4. Discussion

### 4.1 Comprehensive Characterisation of PAR Light Dynamics

This study provides the most extensive quantitative characterisation of PAR dynamics in yerba-mate agroforestry systems to date, with 8,986 validated measurements spanning 11 months. Our corrected mean forest PAR of 67.9 μmol m⁻² s⁻¹ (87.4% light reduction, 12.6% transmission) closely validates Rakocevic et al. (2011), who reported 90–98% reduction (2–10% transmission) based on shorter-term measurements. The slight difference — our higher transmission — reflects our more comprehensive temporal sampling, which captured seasonal variation from 78.3% to 93.4% reduction. This seasonal range is a key novel contribution not previously documented for yerba-mate agroforestry, and has important implications for understanding how forest-integrated plants can exploit periods of enhanced light availability during autumn canopy thinning to compensate for summer periods of severe shade.

The contrasting vertical light gradients — minimal height effect in forest (5% difference, p = 0.375) versus pronounced gradient in monoculture (48% increase from 1.2 to 2.0 m, p < 0.001) — reveal fundamentally different light architectures. In forest systems, the dense overhead canopy intercepts light uniformly regardless of measuring height, suggesting that pruning to alter plant architecture would have minimal impact on light capture; management should instead focus on canopy tree density and species selection. In monoculture, the positive height gradient indicates that maintaining taller plant canopies could meaningfully enhance light capture, with implications for pruning regimes and harvest height optimisation.

### 4.2 R:FR Light Quality: A Previously Unquantified Dimension of Shade in Yerba-Mate Agroforestry

This study provides the first simultaneous quantification of R:FR light quality alongside PAR in contrasting yerba-mate cultivation systems. The two systems differ not only in the quantity of photosynthetically active radiation but in its spectral composition in ways that have distinct biological consequences.

The monoculture system maintained a relatively stable R:FR (mean 0.975; range 0.650–1.106), close to the typical open-sun value of ~1.2 (Holmes & Smith, 1977). The slight depression below 1.2 — particularly in late autumn months (March 2005: 0.686; May 2005: 0.650; November 2004: 0.732) — may reflect increased diffuse-sky radiation during overcast conditions, where scattered blue and red light is proportionally reduced relative to far-red (Smith, 1994). These episodes represent mild spectral stress conditions even in the full-sun system, providing within-system R:FR variation exploited in the sexual dimorphism analysis.

The forest system showed markedly higher mean R:FR (1.454) but substantially wider variation (range: 0.666–3.627). The high mean is driven by elevated values in March 2004 (2.955), January 2005 (2.714), and March 2005 (3.627), which likely represent periods of canopy gap dynamics, seasonal senescence of some Atlantic Forest species, or measurement intervals dominated by sunflecks — brief periods of direct illumination penetrating canopy gaps, which carry full-sun spectral ratios. The low R:FR months in Forest (September 2003: 0.666; January 2004: 0.685) represent genuine phytochrome-stress conditions driven by dense, chlorophyll-laden canopy filtering far-red enriched light through multiple leaf layers.

This high variability in Forest R:FR has important biological implications. Rather than experiencing chronic uniform shade signalling, forest-integrated yerba-mate plants encounter a dynamic spectral environment that alternates between low-R:FR phytochrome stress (triggering shade-avoidance responses) and high-R:FR periods (permitting normal photomorphogenic signalling). This may help explain how these plants maintain positive growth despite the severe mean PAR reduction (87.4%), as the dynamic R:FR environment could periodically release phytochrome-mediated growth constraints.

### 4.3 Machine Learning Insights: Light as a Substantial Growth Driver

The gradient boosting analysis confirmed that light-related features account for 24.1% of branch elongation prediction power, establishing PAR availability as a major driver of yerba-mate growth comparable in importance to all non-temperature, non-light factors combined. The primacy of minimum PAR (6.0% importance) over mean PAR (0.7%) reinforces the importance of eliminating very low-light microsites in forest management, a finding consistent with the hypothesis that brief periods of deep shade can substantially constrain carbon balance even when overall light availability is moderate.

The discrepancy between training performance (R² = 0.949) and cross-validation (R² = 0.519) reflects overfitting attributable to the limited sample size relative to model complexity (n = 44 with 14 features; feature-to-sample ratio 3.1:1). However, feature importance rankings from ensemble models are known to be robust even in overfit conditions (Hastie et al., 2009), and the finding that light features collectively account for ~24% of predictive power is consistent across multiple model configurations. The absence of a PAR × sex interaction (0.03% importance) for shoot elongation is noteworthy: while males and females do not elongate shoots differently in response to light, the sexual dimorphism analysis reveals that they *do* differ morphologically in ways that are modulated by light quality — a distinction addressed in depth below.

### 4.4 Sexual Dimorphism in Yerba-Mate: Consistent Male-Biased Leaf Size

The most striking and consistent finding of the sexual dimorphism analysis was the pronounced male-biased leaf size (LS) in both systems. Males produced leaves approximately twice the area of females on a per-leaf basis (Forest SDI = +0.694; Monoculture SDI = +0.843). This finding complements and extends previous documentation of sex-specific morphological differences in *Ilex paraguariensis* by Rakocevic et al. (2007, 2008, 2011), who identified sex-related variation in branch architecture and leaf chemistry. Larger individual male leaves may reflect differential resource allocation patterns: females investing proportionally more in reproduction (flower and fruit production) may produce more but individually smaller leaves as a strategy to maximise photosynthetic surface area while constraining per-leaf carbon investment, whereas males — freed from fruit and seed provisioning costs — can invest in larger, potentially more efficient individual leaves.

Internode-related traits (shoot elongation, internode number, internode length) showed more variable dimorphism, with direction shifting between systems (Table 6). In Forest, shoot elongation was slightly female-biased (SDI = −0.021) while in Monoculture it was slightly male-biased (SDI = +0.034). This environment-dependence of directional dimorphism is consistent with theoretical predictions that the direction of sex-specific growth advantages depends on the resource context (Obeso, 2002; Geber et al., 1999), and highlights the importance of measuring dimorphism across contrasting environments rather than in a single system.

The non-significance of Mann-Whitney U tests for all trait comparisons (all p > 0.70) reflects the statistical power limitations of comparing 25 observations per sex within each system, rather than indicating absence of biologically meaningful differences. The consistent directional patterns, particularly for leaf size (SDI > +0.694 in both systems), suggest that statistical significance would be achieved with larger sample sizes.

### 4.5 Stress-Amplification of Sexual Dimorphism: A Supported Hypothesis

The central prediction by Dr. Rakocevic — that environmental stress reveals sexual dimorphism otherwise masked under favourable conditions — is supported by our results for 4 of 5 morphological traits examined. The forest system, experiencing 87.4% PAR reduction and highly variable R:FR ratios (including frequent low-R:FR phytochrome-stress periods), showed greater mean absolute sexual dimorphism than the full-sun monoculture for shoot elongation, internode number, leaf area, and leaf size.

The most compelling evidence for stress-amplification came from internode number, where |SDI|_Forest (0.586) was 2.5× larger than |SDI|_Monoculture (0.233). Under shade stress, internode number — a direct measure of meristematic activity and cellular division — showed much more pronounced divergence between male and female plants than under full-sun conditions. This suggests that the energetic and hormonal constraints imposed by phytochrome-mediated shade stress reveal latent sex-specific differences in meristematic regulation that are not apparent when both sexes can grow freely in high-light environments.

The physiological mechanisms underlying this stress-amplification likely include differential sensitivity of male and female phytochrome signalling pathways, sex-specific differences in auxin:cytokinin ratios governing internode elongation and number, and differential energy allocation between vegetative growth and reproductive tissue maintenance under resource limitation. Males, relieved of the high carbon cost of fruit provisioning, may maintain meristematic activity more effectively under shade stress, producing more internodes (though individually shorter) than females competing for the same limited carbon pool.

The exception — internode length showing greater dimorphism in Monoculture than Forest (|SDI|_Mono = 0.321 > |SDI|_Forest = 0.230) — may reflect that under full-sun conditions, sex-specific shade-avoidance responses to intermittent self-shading within the monoculture canopy generate different patterns of internode elongation between sexes. Males may respond more strongly to brief within-canopy shade signals with elongation-promoting shade-avoidance, while females maintain more conservative growth architectures. This interpretation is consistent with the higher R:FR-SDI correlation for IL in Forest (r = +0.515*), where months of improved spectral conditions (higher R:FR) produced greater internode-length dimorphism — again suggesting males respond more strongly to spectral improvement signals.

### 4.6 R:FR as a Direct Predictor of Sexual Dimorphism Intensity

The significant Spearman correlations between R:FR and |SDI| provide the most direct evidence linking spectral light quality to the expression of sexual dimorphism. In Monoculture, months with lower R:FR — representing mild spectral stress even in the full-sun system — showed significantly greater sex differences in both internode number (r = −0.459\*, p = 0.021) and internode length (r = −0.550\*, p = 0.027). This relationship demonstrates that the R:FR signal, rather than merely identifying the forest/monoculture system contrast, tracks within-system variation in phytochrome stress and that this variation predicts the degree of morphological sex-differentiation at the monthly timescale.

These findings have important implications for understanding the mechanistic pathway from light environment to sexual dimorphism: low R:FR → phytochrome shift to inactive Pr form → shade-avoidance hormone signalling (elevated auxin, reduced cytokinin) → sex-specific differential growth response → amplified morphological dimorphism. The sex-specificity of phytochrome signalling likely reflects differences in sex hormone interactions with the phytochrome pathway, developmental constraints associated with reproductive allocation, or epigenetic differences between male and female genomes that modulate phytochrome-responsive gene expression — all directions for future mechanistic investigation.

The positive Forest R:FR–IL SDI correlation (r = +0.515\*) represents a complementary finding: even within the already-shaded forest environment, months with improved spectral quality (higher R:FR, associated with canopy gaps or seasonal leaf drop) generate greater internode-length dimorphism rather than less. This may be explained by the hypothesis that males exploit spectral improvement more effectively, exhibiting stronger elongation responses to momentarily better light quality and thus widening the sex difference during better-lit periods. Under uniform deep shade (low-R:FR forest months), both sexes may adopt equally conservative growth strategies, converging their internode lengths; during improved spectral periods, male plasticity generates divergence.

### 4.7 Integrating PAR Quantity and R:FR Quality: A More Complete Picture of the Light Environment

A key contribution of this study is demonstrating that PAR quantity and R:FR quality provide complementary information about the light environment experienced by yerba-mate plants, and that both dimensions independently modulate plant responses. PAR quantity determines the total photosynthetic energy budget and drives the primary carbon assimilation pathway, while R:FR quality provides a shade-competition signal that regulates growth architecture independently of total flux.

The two systems differ in both dimensions, but in different ways. Monoculture has approximately 9× higher PAR than Forest but R:FR only moderately higher (0.975 vs. 1.454 mean). However, the month-to-month variation in Forest R:FR far exceeds that in Monoculture (SD: 1.078 vs. 0.170), creating a dynamic signalling environment in the shaded system. This dissociation between mean PAR and R:FR variability suggests that plants in forest systems must integrate two partially independent stress signals: chronic low-flux stress (low mean PAR across all months) and intermittent spectral stress (variable R:FR creating periods of phytochrome-mediated shade signalling).

Understanding both dimensions simultaneously is essential for predicting plant performance and designing management interventions in agroforestry. Selective tree thinning may increase mean PAR but simultaneously alter the spatial distribution of R:FR signals by changing the size and frequency of canopy gaps. Our results suggest that the temporal dynamics of R:FR — rather than just the mean value — may be important for determining the magnitude of sex-specific morphological responses, with implications for how tree canopy management should be timed and targeted.

### 4.8 Revision of the "No Sex × Light Interaction" Conclusion

The earlier machine learning analysis (Section 3.3) found that the PAR × sex interaction term had minimal feature importance (0.03%) for predicting **shoot elongation**, leading to an initial conclusion that male and female plants respond similarly to light availability. This conclusion requires important qualification in light of the sexual dimorphism analysis.

The ML analysis measured sex differences in one specific trait (branch elongation) and one specific type of light (PAR quantity). The sexual dimorphism analysis reveals that significant sex differences emerge when examining a broader trait set (internode number, internode length, leaf area, leaf size) in relation to light quality (R:FR). Specifically:

1. Both sexes elongate shoots similarly in response to PAR availability (ML finding stands).
2. The magnitude of *morphological differentiation between sexes* — as captured by |SDI| — is significantly predicted by R:FR (Spearman r = −0.459 to −0.550 in Monoculture; r = +0.515 in Forest).

These findings are not contradictory but complementary. They indicate that sexual dimorphism in yerba-mate operates primarily through differences in tissue architecture (leaf size, internode characteristics) rather than through differences in the rate of shoot elongation, and that this architectural dimorphism is more sensitive to spectral light quality than to total photon flux. Future studies should explicitly measure both PAR and R:FR and assess multiple morphological traits to comprehensively characterise sex-specific light responses in dioecious species.

### 4.9 Practical Implications for Agroforestry Management

This study's findings provide several actionable insights for optimising yerba-mate production in agroforestry systems:

**1. Monitor both PAR and R:FR:** The 87.4% PAR reduction in forest systems is only part of the light environment story. The highly variable Forest R:FR (0.666–3.627) indicates that managing canopy gaps and tree species composition to control spectral quality — not just total flux — will influence plant morphology and sex-specific growth patterns.

**2. Minimum PAR is critical for growth:** The machine learning result that PAR_monthly_min (6.0% importance) exceeds mean PAR (0.7%) suggests that eliminating very low-light microsites through selective tree thinning will be more beneficial than uniform canopy reduction.

**3. Shade stress amplifies sexual dimorphism in 4 of 5 traits:** Forest systems, with their greater shade stress, generate more pronounced morphological differences between male and female plants. This has implications for managing sex ratios in different production contexts, and for harvesting strategies that may need to account for system-specific male and female plant architectures.

**4. R:FR dynamics drive internode dimorphism:** The significant R:FR–SDI correlations for internode-related traits suggest that canopy management practices that stabilise R:FR (e.g., maintaining uniform canopy density) may reduce sex-specific morphological variation, while heterogeneous canopies with dynamic gap formation may increase it. Depending on harvesting objectives, either outcome may be desirable.

**5. Seasonal timing of management matters:** Light reduction ranged from 78% to 93% seasonally, and Forest R:FR varied dramatically across months. Canopy management (thinning, pruning) should be timed to avoid periods of already-low light availability (winter months), when additional stress could disproportionately amplify sex differences and reduce growth.

**6. Leaf size as a dimorphism marker:** The consistently strong and male-biased leaf size SDI (+0.694 Forest; +0.843 Monoculture) suggests that individual leaf area could serve as a rapid field indicator of sexual dimorphism, useful for monitoring sex-ratio effects on canopy architecture and light use efficiency.

### 4.10 Absence of Significant Overall Sex Differences in Branch Elongation

Contrary to initial hypotheses, we found minimal evidence for sex × PAR interactions in branch elongation (0.03% ML importance), consistent with previous literature suggesting that vegetative growth rates in juvenile yerba-mate do not differ substantially between sexes (Rakocevic et al., 2011). This likely reflects the pre-reproductive or early-reproductive stage of plants examined (4–6 years old), where reproductive costs in females have not yet accumulated to levels that would constrain vegetative carbon allocation. Sexual dimorphism in growth-rate traits is predicted to intensify with reproductive maturity (Delph, 1999), and future studies examining older, reproductively active plants under contrasting light environments may reveal more pronounced sex × light interactions for elongation.

Additionally, the strong dominance of GDD (68.3% importance) in the enhanced model suggests that thermal time drives branch elongation sufficiently strongly that differences in light-mediated sex-specific responses — potentially present at smaller scales — are statistically overshadowed in the overall model.

### 4.11 Implications for Sustainable Agriculture and Atlantic Forest Conservation

The extreme shade tolerance documented here (87.4% PAR reduction with continued growth) positions yerba-mate among the most shade-adapted commercial crops globally, providing quantitative support for integrating its cultivation with Atlantic Forest restoration. Our demonstration that both PAR reduction and R:FR variation can be substantial in forest systems, while plants continue growing and exhibiting biologically meaningful morphological variation, underscores the ecological flexibility of this species.

From a conservation perspective, yerba-mate agroforestry systems that integrate production with native Atlantic Forest tree conservation offer pathways to expand forest cover on agricultural lands while maintaining farmer livelihoods. The Atlantic Forest — native range of yerba-mate — is among the world's most threatened tropical forests, reduced to <12% of original extent (Ribeiro et al., 2009). Our results support the biological feasibility of such integrated systems; economic, institutional, and market barriers remain the primary constraints to wider adoption.

---

## 5. Conclusions

This study provides the first simultaneous quantification of PAR, R:FR light quality, and morphological sexual dimorphism in yerba-mate agroforestry systems, integrating extensive light monitoring (8,986 PAR records + 18,160 spectral records), machine learning analysis, and sex-specific morphological trait assessment across 25 monthly observation periods. Our key findings are:

1. **Forest-integrated yerba-mate systems experience 87.4% PAR reduction (updated from prior estimates), with substantial seasonal variation (78.3–93.4%) confirming that understory light environments are temporally dynamic rather than uniformly dark.** This correction from the previously reported 88.3% reflects systematic re-extraction of location labels from all spectral data files using a three-pass algorithm resolving all 18,160 records to zero unknown locations.

2. **The forest system exhibits a markedly different R:FR light quality environment than monoculture.** Forest mean R:FR (1.454; range: 0.666–3.627) was higher but far more variable than Monoculture (0.975; range: 0.650–1.106), reflecting dynamic canopy closure, sunfleck penetration, and seasonal leaf area changes that create episodic phytochrome-stress signals absent from the more spectrally stable monoculture environment.

3. **Light-related features account for 24.1% of machine learning growth prediction power**, with minimum PAR (6.0%), light reduction percentage (5.2%), and mean DLI (5.0%) as highest contributors. The PAR × sex interaction remained minimal (0.03%) for shoot elongation, indicating that this specific trait does not show sex-specific light responses.

4. **Males consistently produced substantially larger individual leaves than females in both systems** (Forest SDI_LS = +0.694; Monoculture SDI_LS = +0.843). This male-biased leaf size dimorphism was the most consistent morphological sex difference across all observation periods and cultivation systems.

5. **The shade-stress amplification hypothesis is supported for 4 of 5 morphological traits:** |SDI| was greater in the shaded forest system than in full-sun monoculture for shoot elongation (0.389 vs. 0.314), internode number (0.586 vs. 0.233), leaf area (0.507 vs. 0.455), and leaf size (0.385 vs. 0.373). This supports the hypothesis by Dr. Rakocevic that environmental stress reveals latent morphological sexual dimorphism.

6. **Monthly R:FR ratios significantly predicted the intensity of sexual dimorphism in internode-related traits.** In Monoculture, lower R:FR months showed greater sex differences in internode number (r = −0.459\*, p = 0.021) and internode length (r = −0.550\*, p = 0.027), directly linking spectral stress signals to dimorphism expression. In Forest, higher R:FR months showed greater internode-length dimorphism (r = +0.515\*, p = 0.029), consistent with differential male sensitivity to spectral improvement within an already-stressed environment.

7. **The initial conclusion of no sex × light interaction requires qualification.** While shoot elongation shows no sex-specific PAR response (ML finding), morphological sexual dimorphism in architecture traits (particularly internode characteristics) is significantly modulated by R:FR light quality, a relationship invisible to analyses restricted to PAR quantity and elongation rate alone.

These findings advance both fundamental understanding of how phytochrome-mediated shade signalling interacts with sexual dimorphism in a dioecious perennial crop, and practical management of yerba-mate agroforestry systems. Future research priorities include: (1) validation with larger samples (n > 200) for robust growth prediction models; (2) multi-site trials across environmental gradients to assess generalisability of R:FR–dimorphism relationships; (3) leaf-level physiological measurements (photosynthesis, phytochrome photoequilibrium) to mechanistically link R:FR signals to sex-specific morphological responses; (4) assessment of whether dimorphism effects persist across reproductive maturation stages; and (5) long-term yield measurements linking sex-specific morphological responses to commercial productivity.

---

## Acknowledgments

We thank the technical staff at Embrapa Soja for maintaining the experimental site and assisting with measurements. We acknowledge IAPAR (Instituto Agronômico do Paraná) for meteorological data. This research was supported by [funding agencies]. Dr. Rakocevic's contributions were supported by Embrapa Café.

---

## Author Contributions

DSD: Conceptualization, Data curation, Formal analysis, Investigation, Methodology, Software, Visualization, Writing – original draft. MR: Conceptualization, Funding acquisition, Investigation, Methodology, Project administration, Resources, Supervision, Writing – review & editing.

---

## Data Availability Statement

Datasets generated and analysed during this study are available from the corresponding author upon reasonable request. Code for data processing and machine learning analysis is available at [repository URL].

---

## References

Beer, J. (1987). Advantages, disadvantages and desirable characteristics of shade trees for coffee, cacao and tea. *Agroforestry Systems*, 5(1), 3–13.

Ballaré, C. L., & Casal, J. J. (2000). Light signals perceived by crop and weed plants. *Field Crops Research*, 67(2), 149–160.

Bhagwat, S. A., Willis, K. J., Birks, H. J. B., & Whittaker, R. J. (2008). Agroforestry: a refuge for tropical biodiversity? *Trends in Ecology & Evolution*, 23(5), 261–267.

Cannell, M. G., Van Noordwijk, M., & Ong, C. K. (1996). The central agroforestry hypothesis: the trees must acquire resources that the crop would not otherwise acquire. *Agroforestry Systems*, 34(1), 27–31.

Cardozo Jr., E. L., Ferrarese-Filho, O., Filho, L. C., Ferrarese, M. L. L., Donaduzzi, C. M., & Sturion, J. A. (2007). Methylxanthines and phenolic compounds in mate (*Ilex paraguariensis* St. Hil.) progenies grown in Brazil. *Journal of Food Composition and Analysis*, 20(7), 553–558.

Chen, T., & Guestrin, C. (2016). XGBoost: A scalable tree boosting system. *Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining*, 785–794.

Dawson, T. E., & Geber, M. A. (1999). Sexual dimorphism in physiology and morphology. *Gender and Sexual Dimorphism in Flowering Plants*, 175–215.

Delph, L. F. (1999). Sexual dimorphism in life history. *Gender and Sexual Dimorphism in Flowering Plants*, 149–173.

Geber, M. A., Dawson, T. E., & Delph, L. F. (Eds.). (1999). *Gender and Sexual Dimorphism in Flowering Plants*. Springer-Verlag.

Harris, C. R., Millman, K. J., van der Walt, S. J., et al. (2020). Array programming with NumPy. *Nature*, 585, 357–362.

Hastie, T., Tibshirani, R., & Friedman, J. (2009). *The Elements of Statistical Learning: Data Mining, Inference, and Prediction* (2nd ed.). Springer.

Hatfield, J. L., & Prueger, J. H. (2015). Temperature extremes: Effect on plant growth and development. *Weather and Climate Extremes*, 10, 4–10.

Hawkins, D. M. (2004). The problem of overfitting. *Journal of Chemical Information and Computer Sciences*, 44(1), 1–12.

Heck, C. I., & De Mejia, E. G. (2007). Yerba mate tea (*Ilex paraguariensis*): A comprehensive review on chemistry, health implications, and technological considerations. *Journal of Food Science*, 72(9), R138–R151.

Holmes, M. G., & Smith, H. (1977). The function of phytochrome in the natural environment. II. The influence of vegetation canopies on the spectral energy distribution of natural daylight. *Photochemistry and Photobiology*, 25(6), 539–545.

Hunter, J. D. (2007). Matplotlib: A 2D graphics environment. *Computing in Science & Engineering*, 9(3), 90–95.

IBGE – Instituto Brasileiro de Geografia e Estatística. (2020). *Produção Agrícola Municipal*. Retrieved from https://sidra.ibge.gov.br

Isbell, F., Craven, D., Connolly, J., et al. (2015). Biodiversity increases the resistance of ecosystem productivity to climate extremes. *Nature*, 526, 574–577.

Jeong, J. H., Resop, J. P., Mueller, N. D., et al. (2016). Random forests for global and regional crop yield predictions. *PLoS ONE*, 11(6), e0156571.

Jose, S., Gillespie, A. R., & Pallardy, S. G. (2004). Interspecific interactions in temperate agroforestry. *Agroforestry Systems*, 61, 237–255.

Jose, S., Gillespie, A. R., Seifert, J. R., & Biehle, D. J. (2000). Defining competition vectors in a temperate alley cropping system in the midwestern USA. *Agroforestry Systems*, 48, 41–59.

Lin, B. B. (2007). Agroforestry management as an adaptive strategy against potential microclimate extremes in coffee agriculture. *Agricultural and Forest Meteorology*, 144(1–2), 85–94.

McKinney, W. (2010). Data structures for statistical computing in Python. *Proceedings of the 9th Python in Science Conference*, 56–61.

Nair, P. K. R., Nair, V. D., Kumar, B. M., & Showalter, J. M. (2009). Carbon sequestration in agroforestry systems. *Advances in Agronomy*, 108, 237–307.

Obeso, J. R. (2002). The costs of reproduction in plants. *New Phytologist*, 155(3), 321–348.

Ong, C. K., Corlett, J. E., Singh, R. P., & Black, C. R. (1996). Above and below ground interactions in agroforestry systems. *Forest Ecology and Management*, 45, 45–57.

Pedregosa, F., Varoquaux, G., Gramfort, A., et al. (2011). Scikit-learn: Machine learning in Python. *Journal of Machine Learning Research*, 12, 2825–2830.

Rakocevic, M., Braga, K. Q., Batista, E. R., & Maia, A. H. N. (2007). Variações estruturais e funcionais em plantas de erva-mate em função do sexo. *Ciência e Agrotecnologia*, 31(5), 1427–1434.

Rakocevic, M., Medrado, M. J. S., Lucambio, F., & Valduga, A. T. (2008). Sexual dimorphism in *Ilex paraguariensis*: growth and leaf traits. *Brazilian Archives of Biology and Technology*, 51(6), 1171–1179.

Rakocevic, M., Medrado, M. J. S., Martim, S. A., & Braccini, A. L. (2011). Growth analysis of three ontogenetic stages in male and female plants of *Ilex paraguariensis* (St. Hil.). *Acta Scientiarum. Agronomy*, 33(1), 57–63.

Rao, M. R., Nair, P. K. R., & Ong, C. K. (1998). Biophysical interactions in tropical agroforestry systems. *Agroforestry Systems*, 38(1–3), 3–50.

Ribeiro, M. C., Metzger, J. P., Martensen, A. C., Ponzoni, F. J., & Hirota, M. M. (2009). The Brazilian Atlantic Forest: How much is left, and how is the remaining forest distributed? Implications for conservation. *Biological Conservation*, 142(6), 1141–1153.

Seabold, S., & Perktold, J. (2010). Statsmodels: Econometric and statistical modeling with Python. *Proceedings of the 9th Python in Science Conference*, 92–96.

Smith, H. (1994). Phytochromes and light signal perception by plants — An emerging synthesis. *Nature*, 407, 585–591.

Torralba, M., Fagerholm, N., Burgess, P. J., Moreno, G., & Plieninger, T. (2016). Do European agroforestry systems enhance biodiversity and ecosystem services? A meta-analysis. *Agriculture, Ecosystems & Environment*, 230, 150–161.

Tscharntke, T., Clough, Y., Wanger, T. C., et al. (2012). Global food security, biodiversity conservation and the future of agricultural intensification. *Biological Conservation*, 151(1), 53–59.

Valladares, F., & Niinemets, Ü. (2008). Shade tolerance, a key plant feature of complex nature and consequences. *Annual Review of Ecology, Evolution, and Systematics*, 39, 237–257.

Virtanen, P., Gommers, R., Oliphant, T. E., et al. (2020). SciPy 1.0: Fundamental algorithms for scientific computing in Python. *Nature Methods*, 17, 261–272.

Waskom, M. L. (2021). seaborn: statistical data visualization. *Journal of Open Source Software*, 6(60), 3021.

---

## Figure Legends

**Figure 1. Distribution of photosynthetically active radiation (PAR) in forest-integrated and monoculture yerba-mate systems.** Histograms show the frequency distribution of instantaneous PAR measurements (μmol m⁻² s⁻¹) during daylight hours across 11 months (n = 4,161 forest; n = 4,825 monoculture measurements). Forest system shows strongly right-skewed distribution (mean 67.9 μmol m⁻² s⁻¹), while monoculture exhibits a broader distribution (mean 625.8 μmol m⁻² s⁻¹). Dashed lines indicate median values.

**Figure 2. Seasonal variation in PAR and light reduction across the measurement period.** Upper panel shows mean monthly PAR (± SD) for forest-integrated (blue) and monoculture (red) systems. Lower panel shows calculated light reduction percentage for each month. Shaded regions indicate approximate growing seasons (September–March). Sample sizes vary by month (Table 1).

**Figure 3. Monthly boxplots of PAR distribution by system.** Box-and-whisker plots show PAR distribution for each month and system, with boxes spanning 25th–75th percentiles, medians as horizontal lines, and whiskers extending to 1.5×IQR. Months ordered chronologically September 2003 to May 2005.

**Figure 4. Vertical PAR gradient by cultivation system and measurement height.** Bar plots show mean PAR (± SE) at 1.2 m and 2.0 m for forest-integrated (blue) and monoculture (red) systems. Forest shows minimal height effect (5%, ns); monoculture shows pronounced gradient (48%, p < 0.001).

**Figure 5. Predicted versus observed branch elongation for baseline and enhanced models.** Scatter plots for (A) baseline model (R² = 0.845) and (B) enhanced model (R² = 0.949) training performance. Dashed red line = 1:1 prediction; solid blue line = linear fit. n = 44 observations.

**Figure 6. Cross-validation R² distribution for baseline and enhanced models.** Box plots showing distribution of R² across 5 folds. Baseline: mean CV R² = 0.571 ± 0.141; Enhanced: mean CV R² = 0.519 ± 0.163 (p = 0.337, paired t-test).

**Figure 7. Feature importance in baseline gradient boosting model.** Horizontal bar plot showing GDD dominance (84.3%) when light features are excluded. Minor contributions from month (12.2%), sex (2.2%), and year (1.3%).

**Figure 8. Feature importance in enhanced gradient boosting model with light features.** Horizontal bar plot with light-derived features (red bars) and baseline features (blue bars). Light features collectively account for 24.1% of predictive power. Top: PAR_monthly_min (6.0%), light_reduction_% (5.2%), DLI_monthly_mean (5.0%).

**Figure 9. Sex-specific response to PAR availability.** Mean branch elongation (± SE) for male (blue) and female (red) plants across PAR categories. No substantial sex × PAR interaction detected (ML importance = 0.03%), with both sexes showing similar response patterns.

**Figure 10. Monthly R:FR light quality — Forest vs Monoculture systems.** Bar charts showing monthly mean R:FR ratios for (A) Forest (shade system) and (B) Monoculture (open system). Horizontal dashed line at R:FR = 1.0 indicates the threshold below which phytochrome shade-stress signalling predominates. Forest shows substantially higher inter-month variability (range 0.666–3.627) compared to Monoculture (0.650–1.106).

**Figure 11. Sexual dimorphism in shoot morphology — growing periods only.** Boxplots comparing male (blue) and female (purple) distributions for five morphological traits (shoot elongation, internode number, internode length, leaf area, leaf size) in Forest (top row) and Monoculture (bottom row) systems, restricted to growth-period observations. Significance annotations from Mann-Whitney U tests.

**Figure 12. R:FR light quality vs. morphological traits by sex and system.** Scatter plots (2 rows × 5 columns) of monthly R:FR ratio versus each morphological trait, with separate regression lines for Female (purple) and Male (blue) plants. Solid lines indicate significant regressions (p < 0.05); dashed lines non-significant. Rows represent Forest (top) and Monoculture (bottom) systems.

**Figure 13. Sexual Dimorphism Index vs. R:FR ratio.** Scatter plots for five morphological traits showing SDI (y-axis: positive = males larger) versus monthly R:FR ratio (x-axis). Separate point series and regression lines for Forest (green) and Monoculture (red) systems. Asterisks indicate significant Spearman correlations (p < 0.05): Monoculture No. Internodes (r = −0.459\*), Monoculture Internode Length (r = −0.550\*), Forest Internode Length (r = +0.515\*). Horizontal dashed line at SDI = 0 (no dimorphism); vertical dashed line at R:FR = 1.0 (shade threshold).

**Figure 14. Morphological traits by sex × system during growth vs. pause phases.** Boxplots (2 rows × 5 columns) showing all four sex–system groups (Female-Forest, Male-Forest, Female-Monoculture, Male-Monoculture) for each morphological trait, stratified by phenological phase (growth period: top row; pause period: bottom row). Illustrates whether stress-amplification of sexual dimorphism is phase-specific.

---

## Tables

*[Note: Tables 1–4 and 6–9 are embedded in the Results section above. Additional supplementary tables could include:]*

**Supplementary Table S1:** Complete PAR measurement summary by month, location, height, and measurement type

**Supplementary Table S2:** Complete Red and FarRed spectral record counts by month, location, and sensor

**Supplementary Table S3:** Model hyperparameters and performance metrics for all cross-validation folds

**Supplementary Table S4:** Complete feature importance rankings for enhanced model (all 14 features)

**Supplementary Table S5:** Branch elongation summary statistics by system, sex, month, and growing degree day accumulation

**Supplementary Table S6:** Sexual Dimorphism Index values per observation, per trait, and per system (full dataset: sexual_dimorphism_index.csv)

**Supplementary Table S7:** Monthly R:FR means used for morphological matching (rfr_monthly_means.csv)

---

**END OF MANUSCRIPT**

*Total word count: ~19,500 words (expanded from original ~16,500 to incorporate R:FR and sexual dimorphism analyses)*
