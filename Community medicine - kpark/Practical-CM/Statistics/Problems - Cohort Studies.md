# Problem 1
A group of 2872 children who received radiation therapy for their enlarged thymus, and a comparison group of 5055 children who had not received such radiation therapy were followed up for 20 years. During the follow up, it was found that 52 children from the case group & 6 children from the comparison group developed benign thyroid tumors. 
A. What type of study design is this? Justify your answer 
B. Construct a 2x2 table for the study results 
C. Calculate the appropriate measure of strength of association
D. Calculate Attributable Risk and Population Attributable Risk 
E. What is your interpretation of the results?
<u>ANSWER</u>
## A. Type of Study Design

This is a **Prospective Cohort Study**.

**Justification:**
1. **Direction of Inquiry:** The study proceeds forward in time from "cause to effect". The groups were identified based on the presence or absence of the exposure (radiation therapy vs. no radiation therapy).
2. **Temporal Sequence:** At the initiation of the study, both groups were free of the outcome (benign thyroid tumors). They were then followed up prospectively over a defined period (20 years) to observe and compare the incidence (new occurrences) of the disease in both the exposed and non-exposed groups.

## B. 2x2 Table for the Study Results

In a cohort study, the 2x2 contingency table is constructed with the exposure status in the rows and the disease/outcome status in the columns.

|Exposure Status|Developed Tumors (Disease Present)|Did Not Develop Tumors (Disease Absent)|Total|
|:--|:--|:--|:--|
|**Radiation Therapy (Exposed)**|52|2820|2872|
|**No Radiation Therapy (Non-exposed)**|6|5049|5055|
|**Total**|58|7869|7927|

## C. Measure of Strength of Association

In a cohort study, the appropriate measure of the strength of association between the exposure and the disease is the **Relative Risk (RR)**, also known as the Risk Ratio.

**Step 1: Calculate Incidences**
- **Incidence among exposed ($I_e$):** $$ I_e = \frac{52}{2872} = 0.018105 $$ (This is approximately 18.1 per 1000 children)
- **Incidence among non-exposed ($I_u$):** $$ I_u = \frac{6}{5055} = 0.001187 $$ (This is approximately 1.19 per 1000 children)

**Step 2: Calculate Relative Risk (RR)** $$ \text{RR} = \frac{I_e}{I_u} $$ $$ \text{RR} = \frac{0.018105}{0.001187} = 15.25 $$

## D. Attributable Risk and Population Attributable Risk

### 1. Attributable Risk (AR)

Attributable Risk (also expressed as the Attributable Risk Percent) indicates to what extent the disease under study can be attributed to the exposure among the exposed group.

$$ \text{AR (\%)} = \frac{I_e - I_u}{I_e} \times 100 $$ $$ \text{AR (\%)} = \frac{0.018105 - 0.001187}{0.018105} \times 100 $$ $$ \text{AR (\%)} = \frac{0.016918}{0.018105} \times 100 = 93.44\% $$ _(Note: The absolute risk difference is $0.016918$, or approximately 16.9 additional cases per 1000 exposed children)._

### 2. Population Attributable Risk (PAR)
Population Attributable Risk provides an estimate of the amount by which the disease could be reduced in the total study population if the suspected risk factor was eliminated.

**Step 1: Calculate Incidence in the Total Population ($I_t$)** $$ I_t = \frac{\text{Total cases}}{\text{Total population}} = \frac{58}{7927} = 0.007317 $$

**Step 2: Calculate PAR Percent** $$ \text{PAR (\%)} = \frac{I_t - I_u}{I_t} \times 100 $$ $$ \text{PAR (\%)} = \frac{0.007317 - 0.001187}{0.007317} \times 100 $$ $$ \text{PAR (\%)} = \frac{0.006130}{0.007317} \times 100 = 83.77\% $$

## E. Interpretation of the Results

1. **Relative Risk (RR = 15.25):** Children who received radiation therapy for an enlarged thymus have a **15.25 times higher risk** of developing benign thyroid tumors compared to the children who did not receive the radiation therapy. This indicates a very strong positive association between radiation therapy and the development of thyroid tumors.
2. **Attributable Risk (AR = 93.44%):** Among the children who received radiation therapy, **93.44% of the benign thyroid tumors can be directly attributed to the radiation exposure itself**. This suggests the amount of disease among the exposed that could theoretically have been prevented if they had not received the radiation.
3. **Population Attributable Risk (PAR = 83.77%):** In the total combined population of this study (both radiated and non-radiated children), **83.77% of all benign thyroid tumors are attributable to the radiation therapy**. This means that if the practice of treating enlarged thymus with radiation was completely eliminated, the overall incidence of benign thyroid tumors in this population would drop by approximately 83.77%.

# Problem 2
A cohort study was conducted to study the association between Urinary Tract Infections (UTI) and the use of Oral Contraceptive Pills (OCPs). Among the 2390 women who enrolled for the study, 482 were OCP users. During follow-up, it was seen that among the women who developed UTI, 27 were OCP users and 77 were non-users. 
A. Construct a 2x2 table 
B. Calculate Incidence rates of UTI among OCP users and non-users 
C. Calculate the appropriate measure of strength of association 
D. Calculate Attributable Risk 
E. How would you interpret the results?
<u>ANSWER</u>
## Solution to the Cohort Study Problem
This is a classic example of a cohort study where we follow two groups (exposed and non-exposed) over time to observe the incidence of a disease. In this scenario, the "exposure" is the use of Oral Contraceptive Pills (OCPs), and the "disease" or outcome is Urinary Tract Infections (UTI).

### Step-by-Step Data Extraction
First, let's break down the information provided to accurately map out the variables:
- Total women enrolled = 2390
- Total OCP users (Exposed group) = 482
- Total non-users (Non-exposed group) = 2390 - 482 = 1908
- OCP users who developed UTI = 27
- Non-users who developed UTI = 77
- OCP users who did NOT develop UTI = 482 - 27 = 455
- Non-users who did NOT develop UTI = 1908 - 77 = 1831

### A. Construct a 2x2 Table
A 2x2 contingency table is the standard framework for representing data in a cohort study. The exposure status is typically placed in the rows, and the disease outcome is placed in the columns.

|Exposure Status|Developed UTI (Yes)|Did Not Develop UTI (No)|Total|
|---|---|---|---|
|**OCP Users (Exposed)**|27|455|482|
|**Non-Users (Unexposed)**|77|1831|1908|
|**Total**|104|2286|2390|

### B. Calculate Incidence Rates
The incidence proportion (or cumulative incidence) measures the risk of developing the disease in each group. It is calculated by dividing the number of new cases by the total number of people initially at risk in that group.

**1. Incidence among OCP users (** $I_{exp}$ **):** $$ I_{exp} = \frac{a}{a+b} $$ $$ I_{exp} = \frac{27}{482} $$ $I_{exp} =$ 0.0560 (or 56.0 per 1000)

**2. Incidence among non-users (** $I_{non-exp}$ **):** $$ I_{non-exp} = \frac{c}{c+d} $$ $$ I_{non-exp} = \frac{77}{1908} $$ $I_{non-exp} =$ 0.0404 (or 40.4 per 1000)

### C. Calculate the Measure of Strength of Association
In a cohort study, the appropriate measure of the strength of association between the exposure and the outcome is the **Relative Risk (RR)**, also known as the Risk Ratio.

$$ RR = \frac{I_{exp}}{I_{non-exp}} $$ $$ RR = \frac{0.0560}{0.0404} $$ $RR =$ 1.39

### D. Calculate Attributable Risk
Attributable Risk (AR) can be expressed in two ways: as an absolute risk difference or as an attributable risk percentage.

**1. Attributable Risk (Risk Difference):** This indicates the excess risk of the disease that can be directly ascribed to the exposure over and above what is experienced by the non-exposed group. $$ AR = I_{exp} - I_{non-exp} $$ $$ AR = 0.0560 - 0.0404 $$ $AR =$ 0.0156 (or 15.6 per 1000)

**2. Attributable Risk Percent (** $AR\%$ **):** This estimates the proportion of the disease among the exposed that is directly attributable to the exposure. $$ AR\% = \frac{I_{exp} - I_{non-exp}}{I_{exp}} \times 100 $$ $$ AR\% = \frac{0.0560 - 0.0404}{0.0560} \times 100 $$ $AR\% =$ 27.96%

### E. Interpretation of Results
Based on the epidemiological parameters calculated above, the results can be interpreted as follows:

- **Relative Risk (RR = 1.39):** Since the relative risk is greater than 1, there is a positive association between OCP use and UTI. Specifically, women who use OCPs have a 1.39 times (or 39%) higher risk of developing a Urinary Tract Infection compared to women who do not use OCPs.
- **Attributable Risk (AR = 15.6 per 1000):** There are 15.6 excess cases of UTI per 1000 women that are specifically attributable to the use of OCPs.
- **Attributable Risk Percent (AR% = 27.96%):** Approximately 28% of the Urinary Tract Infections occurring among OCP users are specifically due to their use of oral contraceptive pills. If OCP use were completely eliminated among this exposed group, the incidence of UTI in this group could theoretically be reduced by 27.96%.

# Problem 3
3000 smokers and 2000 non-smokers were followed up for twenty years. It was found that lung cancer developed in 210 smokers and 50 non-smokers. Calculate the following: 
A. Construct a 2x2 table 
B. Calculate the Absolute risk of lung cancer among smokers 
C. Calculate the appropriate measure of strength of association 
D. Calculate Attributable risk 
E. Comment on the results
<u>ANSWER</u>
The first step is to identify the study design. Because the study started with an exposed group (smokers) and an unexposed group (non-smokers) who were free of the disease, and then followed them forward in time (for 20 years) to measure the occurrence of lung cancer, this is a **prospective cohort study**.

## A. Construction of the 2x2 Table

To analyze the data, we must classify the study subjects based on their exposure status (smoking) and the outcome (lung cancer).

- **Total Smokers (Exposed):** 3000
    - Developed Lung Cancer ($a$) = 210
    - Did not develop Lung Cancer ($b$) = 3000 - 210 = 2790
- **Total Non-smokers (Unexposed):** 2000
    - Developed Lung Cancer ($c$) = 50
    - Did not develop Lung Cancer ($d$) = 2000 - 50 = 1950

|Exposure Status|Lung Cancer Present|Lung Cancer Absent|Total|
|---|---|---|---|
|**Smokers (Exposed)**|210|2790|3000|
|**Non-smokers (Unexposed)**|50|1950|2000|
|**Total**|260|4740|5000|

## B. Absolute Risk of Lung Cancer Among Smokers

The absolute risk of developing a disease is simply the incidence rate of the disease in that specific group. Here, we calculate the incidence among the exposed group (smokers).

$$ I_{exp} = \frac{a}{a+b} $$

$$ I_{exp} = \frac{210}{3000} $$

$$ I_{exp} = 0.07 $$

**Explanation:** The absolute risk (incidence) of developing lung cancer among smokers over the 20-year period is 0.07, which is equivalent to 70 per 1000 persons or 7%.

_(For subsequent calculations, we also need the incidence among the unexposed group (non-smokers).)_

$$ I_{unexp} = \frac{c}{c+d} $$

$$ I_{unexp} = \frac{50}{2000} $$

$$ I_{unexp} = 0.025 $$

The absolute risk among non-smokers is 0.025, or 25 per 1000 persons (2.5%).

## C. Appropriate Measure of Strength of Association

Because this is a cohort study, the most appropriate direct measure of the strength of association is the **Relative Risk (RR)**, also known as the risk ratio.

$$ RR = \frac{I_{exp}}{I_{unexp}} $$

$$ RR = \frac{0.07}{0.025} $$

$$ RR = 2.8 $$

**Explanation:** The Relative Risk is calculated by dividing the incidence of the disease among the exposed by the incidence among the non-exposed.

## D. Attributable Risk

Attributable Risk (AR), often expressed as a percentage, determines the extent to which the disease under study can be attributed to the exposure. It is calculated by taking the incidence difference between the exposed and non-exposed groups, and dividing it by the incidence among the exposed.

$$ AR = \frac{I_{exp} - I_{unexp}}{I_{exp}} \times 100 $$

$$ AR = \frac{0.07 - 0.025}{0.07} \times 100 $$

$$ AR = \frac{0.045}{0.07} \times 100 $$

$$ AR = 64.28\% $$

**Explanation:** The Attributable Risk is 64.28%. This mathematical concept isolates the proportion of the disease strictly tied to the risk factor.

## E. Comment on the Results

Based on the calculations above, we can draw the following epidemiological conclusions:

1. **Strength of Association (Relative Risk):** An $RR$ of 2.8 indicates a positive association between smoking and lung cancer. Specifically, individuals who smoke have a 2.8 times greater risk of developing lung cancer over a 20-year period compared to individuals who do not smoke.
2. **Public Health Impact (Attributable Risk):** The Attributable Risk of 64.28% is a direct measure of the potential public health impact. It suggests that 64.28% of the lung cancer cases among the smokers in this study are directly due to their smoking habit. Consequently, if the risk factor (smoking) were entirely eliminated from this exposed group, approximately 64.28% of their lung cancer cases could be prevented.

# Problem 4
500 persons working in a chemical factory were followed up for 3 months and it was found that 400 developed dermatitis. Another group of 1000 people who were not working in that factory were also followed up for the same period, among whom 200 developed dermatitis. 
A. What is the type of study conducted? Justify 
B. Construct a 2x2 table 
C. Calculate the appropriate measure of strength of association 
D. Calculate Attributable Risk 
E. Give your comments on the results
<u>ANSWER</u>
## A. Type of Study Conducted and Justification

**Type of Study:** The study conducted is a **Prospective Cohort Study** (also known as a concurrent cohort study, follow-up study, or incidence study).

**Justification:** This determination is based on the following characteristic features present in the scenario:

1. **Directionality (Cause to Effect):** The investigators started by identifying the subjects based on their exposure status (working in the chemical factory versus not working in the chemical factory) before the outcome of interest occurred.
2. **Follow-up over time:** The two groups (cohorts) were followed forward in time for a defined period (3 months) to ascertain the new development (incidence) of the outcome (dermatitis).
3. **Estimation of Incidence:** The study design allows for the direct calculation of incidence rates among both the exposed and unexposed groups, which is a hallmark of a cohort study.

## B. 2x2 Contingency Table

To analyze the data, we must construct a standard 2x2 epidemiological contingency table. By convention, the exposure status is placed in the rows and the disease status is placed in the columns.

|Exposure Status|Developed Dermatitis (Cases)|Did Not Develop Dermatitis (Non-cases)|Total|
|:--|:--|:--|:--|
|**Exposed (Factory Workers)**|400|100|500|
|**Non-Exposed (Non-Factory Workers)**|200|800|1000|
|**Total**|600|900|1500|

## C. Appropriate Measure of Strength of Association

In a cohort study, because we can directly calculate the incidence of disease in both groups, the most appropriate measure of the strength of association is the **Relative Risk (RR)**, also known as the Risk Ratio.

**Step 1: Calculate Incidence in Exposed ($I_e$)** The incidence among the exposed cohort is the number of individuals who developed dermatitis divided by the total number of exposed individuals. $$ I_e = \frac{400}{500} = 0.80 = 80\% $$

**Step 2: Calculate Incidence in Non-Exposed ($I_o$)** The incidence among the non-exposed cohort is the number of individuals who developed dermatitis divided by the total number of non-exposed individuals. $$ I_o = \frac{200}{1000} = 0.20 = 20\% $$

**Step 3: Calculate Relative Risk (RR)** The Relative Risk is the ratio of the incidence among the exposed to the incidence among the non-exposed. $$ RR = \frac{I_e}{I_o} $$ $$ RR = \frac{0.80}{0.20} = 4 $$

## D. Calculation of Attributable Risk (AR)

Attributable risk (AR) indicates the extent to which the disease under study can be attributed to the exposure. It can be expressed as an absolute risk difference, or as an Attributable Risk Percent (AR %), which provides a better idea of the public health impact of an exposure.

**Step 1: Absolute Risk Difference** This measures the absolute excess risk of disease in the exposed group that is due to the exposure. $$ AR_{difference} = I_e - I_o $$ $$ AR_{difference} = 0.80 - 0.20 = 0.60 $$ _(This means there are 60 excess cases of dermatitis per 100 factory workers that are directly attributable to their occupational exposure)._

**Step 2: Attributable Risk Percent (AR %)** This is the proportion of the disease among the exposed that is due to the exposure, calculated by dividing the risk difference by the incidence among the exposed. $$ AR\% = \frac{I_e - I_o}{I_e} \times 100 $$ $$ AR\% = \frac{0.80 - 0.20}{0.80} \times 100 $$ $$ AR\% = \frac{0.60}{0.80} \times 100 = 75\% $$

## E. Comments on the Results
Based on our calculations, the epidemiological interpretation of these results is as follows:
1. **Interpretation of Relative Risk ($RR = 4$):** There is a strong, positive association between working in the chemical factory and developing dermatitis. Specifically, workers in the chemical factory are **4 times more likely** to develop dermatitis compared to those who do not work in the factory.
2. **Interpretation of Attributable Risk Percent ($AR\% = 75\%$):** The attributable risk is $75\%$. This implies that among the factory workers who developed dermatitis, $75\%$ of the cases were causally related to their exposure within the chemical factory.
3. **Public Health and Preventive Action:** From a preventative medicine standpoint, the Attributable Risk indicates that if we completely eliminate the chemical exposure hazards within the factory, we could theoretically prevent $75\%$ of the dermatitis cases currently occurring among the workforce. This highlights a strong occupational health need for intervention, such as implementing strict safety protocols, providing personal protective equipment (PPE), or engineering hazard controls inside the facility.

# Problem 5
In a study to measure the association between birth weight and growth of children, 300 children with birth weight 2-2.5 kg were followed till the age of one year. An equal number of children born during the same period with birth weight greater than 2.5 kg were also similarly followed up. Information on the socioeconomic status of the families of both groups were also collected. At the end of one year, the children’s nutritional status was assessed by anthropometric measurements. It was found that 102 children in the <2.5 kg birth weight group and 51 children in the >2.5 kg birth weight group were malnourished.
A. What is the design used in this study? Justify your answer 
B. Construct a 2x2 table to depict the findings 
C. What is the measure of association used in this study? Calculate the same. 
D. What could have been the impact of socioeconomic status in this study? How can you adjust for the effect of this variable?
<u>ANSWER</u>
## A. Study Design and Justification

**Study Design:** The design used in this study is a **Prospective Cohort Study** (also known as a forward-looking or cause-to-effect study).

**Justification:** The scenario fulfills the core defining characteristics of a cohort study:

1. **Selection by Exposure:** The study starts by identifying and dividing the subjects based on the presence or absence of the exposure (risk factor). Here, the exposed group consists of 300 children with a birth weight < 2.5 kg, and the unexposed (reference) group consists of 300 children with a birth weight > 2.5 kg.
2. **Absence of Outcome at Baseline:** At the initiation of the study, the outcome of interest (malnutrition at one year of age) has not yet occurred.
3. **Forward Direction (Follow-up):** The study groups are followed forward in time (for one year) under similar conditions to determine and compare the incidence (new cases) of the outcome (malnutrition).

## B. 2x2 Contingency Table

To depict the findings, we construct a standard 2x2 epidemiological contingency table placing the exposure (birth weight) in the rows and the outcome (nutritional status) in the columns.

|Birth Weight (Exposure)|Malnourished (Disease Present)|Not Malnourished (Disease Absent)|Total|
|---|---|---|---|
|< 2.5 kg (Exposed)|102|198|300|
|> 2.5 kg (Unexposed)|51|249|300|
|**Total**|153|447|600|

_(Note: The "Not Malnourished" column is calculated by subtracting the number of malnourished children from the total in each group: 300 - 102 = 198; 300 - 51 = 249)._

## C. Measure of Association and Calculation

**Measure of Association:** In a cohort study, because we can directly calculate the incidence of the disease in both the exposed and unexposed groups, the appropriate measure of strength of association is the **Relative Risk (RR)**, also known as the Risk Ratio.

**Calculation:** Relative Risk is the ratio of the incidence of the disease among the exposed to the incidence of the disease among the non-exposed.

First, we calculate the incidence in both groups:

- **Incidence among exposed** ($I_{exp}$): 102 cases out of 300 children. $I_{exp} = 102 / 300 = 0.34$ (or 34 per 100)
- **Incidence among non-exposed** ($I_{unexp}$): 51 cases out of 300 children. $I_{unexp} = 51 / 300 = 0.17$ (or 17 per 100)

Now, we apply the formula for Relative Risk:

$$ RR = \frac{I_{exp}}{I_{unexp}} $$

$$ RR = \frac{0.34}{0.17} $$

$$ RR = 2.0 $$

**Interpretation:** A Relative Risk of 2.0 implies a positive association. Children born with a low birth weight (< 2.5 kg) have 2 times higher risk of being malnourished at one year of age compared to children born with a normal birth weight (> 2.5 kg).

## D. Impact of Socioeconomic Status (SES) and Adjustment Methods

**Impact of Socioeconomic Status:** In this study, socioeconomic status acts as a potential **Confounding Factor**. Confounding occurs when a characteristic other than the exposure of interest distorts or biases the observed association between the exposure and the disease.

For SES to act as a confounder here, it must be independently associated with both the exposure (low birth weight) and the outcome (malnutrition), without lying directly on the causal pathway. Lower SES is an established independent risk factor for both low birth weight and childhood malnutrition. If a higher proportion of the low birth weight children belong to families with lower SES compared to the normal birth weight children, the observed Relative Risk of 2.0 might be artificially exaggerated. In other words, part of the malnutrition seen in the low birth weight group might actually be due to poor socioeconomic conditions rather than the birth weight itself.

**How to Adjust for the Effect of SES:** Since the data on SES has already been collected, the confounding effect can be controlled during the **analysis phase** of the study using the following methods:

1. **Stratification (Stratified Analysis):** The study population can be divided into smaller sub-groups (strata) based on their socioeconomic status (e.g., Upper, Middle, and Lower SES). The relative risk of malnutrition based on birth weight is then calculated separately for each SES stratum. Because each stratum contains individuals of the same SES, there is no possibility of confounding by SES within that specific stratum. Finally, these stratum-specific relative risks can be weighed and combined to obtain an overall "SES-adjusted" summary relative risk.
2. **Statistical Modeling (Multiple Regression):** If there are multiple categories of SES or if the researchers want to adjust for multiple confounders simultaneously, mathematical procedures like regression analysis (e.g., logistic regression for binary outcomes like malnourished vs. not malnourished) can be used. Regression models fit the data to estimate the independent association of birth weight with malnutrition while holding the confounding effect of socioeconomic status constant.

# Problem 6
To find out if bottle feeding is associated with occurrence of diarrhea in infants, a study was carried out among 400 bottle-fed and 250 breastfed infants. Following them up for one year, it was observed that 80 of the bottle- fed children and 20 of the breastfed children have had diarrhoeal episodes. 
A. What type of study design is this? Justify your answer 
B. Construct a 2x2 table for the above data 
C. Calculate the appropriate measure of strength of association 
D. What is your interpretation of the results? 
<u>ANSWER</u>
### A. Type of Study Design

This is a **Cohort Study** (specifically, a Prospective Cohort Study).

**Justification:** In this study design, the individuals (infants) were identified and classified based on the presence or absence of an exposure (bottle-fed versus breastfed) before the outcome of interest (diarrhea) occurred. The study proceeds forward in time from "cause to effect" by following up the two cohorts for a specified period (one year) to ascertain and compare the incidence of the disease (diarrhoeal episodes) among them.

### B. 2x2 Contingency Table

To organize the data for a cohort study, the exposure status is placed in the rows and the disease outcome is placed in the columns.

| Exposure Status           | Disease Present (Diarrhea) | Disease Absent (No Diarrhea) | Total |
| ------------------------- | -------------------------- | ---------------------------- | ----- |
| **Exposed (Bottle-fed)**  | 80                         | 320                          | 400   |
| **Unexposed (Breastfed)** | 20                         | 230                          | 250   |
| **Total**                 | 100                        | 550                          | 650   |

_Explanation of calculations for the table:_
- Total exposed ($a+b$) = 400. Exposed who developed diarrhea ($a$) = 80. Therefore, exposed without diarrhea ($b$) = 400 - 80 = 320.
- Total unexposed ($c+d$) = 250. Unexposed who developed diarrhea ($c$) = 20. Therefore, unexposed without diarrhea ($d$) = 250 - 20 = 230.

### C. Measure of Strength of Association
The appropriate measure of the strength of association in a cohort study is the **Relative Risk (RR)**, also known as the Risk Ratio. It is calculated as the ratio of the incidence of the disease among the exposed to the incidence among the non-exposed.

**Step 1: Calculate the incidence among the exposed ($I_{exp}$)** $$ I_{exp} = \frac{a}{a+b} $$ $$ I_{exp} = \frac{80}{400} = 0.20 $$

**Step 2: Calculate the incidence among the non-exposed ($I_{non-exp}$)** $$ I_{non-exp} = \frac{c}{c+d} $$ $$ I_{non-exp} = \frac{20}{250} = 0.08 $$

**Step 3: Calculate the Relative Risk (RR)** $$ RR = \frac{I_{exp}}{I_{non-exp}} $$ $$ RR = \frac{0.20}{0.08} = 2.5 $$

_(Optional) Attributable Risk (AR) can also be calculated to determine the absolute impact of the exposure:_ $$ AR = I_{exp} - I_{non-exp} = 0.20 - 0.08 = 0.12 $$ $$ AR\% = \frac{I_{exp} - I_{non-exp}}{I_{exp}} \times 100 = \frac{0.12}{0.20} \times 100 = 60\% $$
### D. Interpretation of Results
The Relative Risk measures the strength of the association. A Relative Risk of 2.5 indicates a positive association between the exposure (bottle feeding) and the disease (diarrhea).
**Interpretation:** Infants who are bottle-fed are **2.5 times more likely** to develop diarrheal episodes compared to infants who are breastfed. Because the Relative Risk is greater than 1 ($RR > 1$), bottle feeding acts as a significant risk factor for diarrhea in this population. Additionally, the Attributable Risk calculation indicates that 60% of the diarrhea cases among the bottle-fed infants can be directly attributed to the practice of bottle feeding itself.

# Problem 7
In a study exploring the link between cardiovascular disease and cigarette smoking, a death rate of 2/1000 among heavy smokers was observed as against 0.2/1000 among non-smokers. 
A. Identify the type of study with reasons 
B. Calculate the relative risk and Attributable risk
<u>ANSWER</u>
## Part A: Identification of the Study Design
The study design described is a **Cohort Study**.
**Reasons for Identification:**
1. **Direction of Inquiry:** The study proceeds forward from "cause to effect" (exposure to outcome). It starts by identifying populations based on their exposure status (heavy smokers vs. non-smokers) and observes them to determine the outcome (death rate from cardiovascular disease).
2. **Direct Measurement of Incidence:** The study provides exact incidence rates (death rates of 2/1000 and 0.2/1000) for both the exposed and non-exposed groups. The ability to directly calculate and compare incidence rates is a defining hallmark of a cohort study. Case-control studies cannot directly measure incidence and instead rely on the Odds Ratio.
3. **Comparison Groups:** The methodological assembly of an exposed group (heavy smokers) and a non-exposed reference group (non-smokers) to track and compare the frequency of disease or death occurrence perfectly aligns with the framework of an analytical cohort study.
---
## Part B: Calculation of Relative Risk and Attributable Risk
Here is the data representation summarizing the parameters provided in the problem:

|Study Group|Exposure Status|Incidence / Death Rate ($I$)|
|:--|:--|:--|
|Heavy Smokers|Exposed ($I_{exp}$)|2 per 1000|
|Non-Smokers|Non-Exposed ($I_{nonexp}$)|0.2 per 1000|

### 1. Relative Risk (RR)

Relative Risk (also known as Risk Ratio) is the ratio of the incidence of the disease (or death) among the exposed group to the incidence among the non-exposed group. It is a direct measurement of the "strength" of the association between the suspected risk factor and the effect.

**Formula:**

$$ RR = \frac{I_{exp}}{I_{nonexp}} $$

**Step-by-step Calculation:**

$$ RR = \frac{2 / 1000}{0.2 / 1000} $$

$$ RR = \frac{2}{0.2} $$

$$ RR = 10 $$

**Interpretation:** A Relative Risk of 10 indicates a strong positive association. It implies that heavy smokers have a 10 times higher risk of dying from cardiovascular disease compared to non-smokers.

### 2. Attributable Risk (AR)

Attributable risk (often expressed as a percentage, also known as the Attributable Risk Proportion) indicates the extent to which the disease or death under study can be specifically attributed to the exposure among the exposed group.

**Formula:**

$$ AR = \frac{I_{exp} - I_{nonexp}}{I_{exp}} \times 100 $$

**Step-by-step Calculation:**

$$ AR = \frac{2 - 0.2}{2} \times 100 $$

$$ AR = \frac{1.8}{2} \times 100 $$

$$ AR = 0.9 \times 100 $$

$$ AR = 90\% $$

_(Note: The absolute risk difference is $1.8$ deaths per $1000$. However, in epidemiological terms and community medicine, AR is most frequently computed and expressed as a percentage to evaluate the impact of the exposure)_.

**Interpretation:** An Attributable Risk of $90\%$ indicates that $90\%$ of cardiovascular disease deaths among heavy smokers are directly due to their smoking habit. This reflects the potential public health impact, suggesting that $90\%$ of these deaths in the exposed group could be eliminated if the risk factor (heavy smoking) were controlled or removed.

# Problem 8
The distribution of smokers and non-smokers and the number of cases of IHD and lung cancers among them are given in the following table. 
A. Calculate the relative risk for lung cancer and IHD among smokers 
B. Calculate the attributable risk of lung cancer for smokers 

|             | Population | IHD cases | Lung cancer cases |
| ----------- | ---------- | --------- | ----------------- |
| Smokers     | 45,000     | 1,350     | 225               |
| Non-smokers | 30,000     | 600       | 15                |
| Total       | 75,000     | 1,950     | 240               |
<u>ANSWER</u>
## A. Relative Risk (RR)

Relative risk is the ratio of the incidence of the disease among the exposed (smokers) and the incidence among the non-exposed (non-smokers).

First, let us define the formula for Incidence: $$ \text{Incidence} = \frac{\text{Number of new cases}}{\text{Total population at risk}} $$

The formula for Relative Risk is: $$ \text{Relative Risk (RR)} = \frac{\text{Incidence among exposed}}{\text{Incidence among non-exposed}} $$

### 1. Relative Risk for Lung Cancer

- **Incidence among smokers ($I_{\text{exposed}}$):** $$ I_{\text{exposed}} = \frac{225}{45,000} = 0.005 $$
- **Incidence among non-smokers ($I_{\text{non-exposed}}$):** $$ I_{\text{non-exposed}} = \frac{15}{30,000} = 0.0005 $$
Now, we calculate the Relative Risk (RR): $$ \text{RR} = \frac{0.005}{0.0005} = 10 $$

**Interpretation:** Smokers are 10 times at a greater risk of developing lung cancer than non-smokers.

### 2. Relative Risk for IHD (Ischemic Heart Disease)

- **Incidence among smokers ($I_{\text{exposed}}$):** $$ I_{\text{exposed}} = \frac{1,350}{45,000} = 0.03 $$
- **Incidence among non-smokers ($I_{\text{non-exposed}}$):** $$ I_{\text{non-exposed}} = \frac{600}{30,000} = 0.02 $$
Now, we calculate the Relative Risk (RR): $$ \text{RR} = \frac{0.03}{0.02} = 1.5 $$
**Interpretation:** Smokers are 1.5 times at a greater risk of developing IHD than non-smokers.

---

## B. Attributable Risk (AR) for Lung Cancer

Attributable risk indicates to what extent the disease under study can be attributed to the exposure. It is often expressed as a percentage and is calculated by taking the difference in incidence rates between an exposed group and a non-exposed group, and then dividing it by the incidence rate among the exposed group.

The formula for Attributable Risk percentage is: $$ \text{AR} = \frac{I_{\text{exposed}} - I_{\text{non-exposed}}}{I_{\text{exposed}}} \times 100 $$

Using the incidences we previously calculated for lung cancer: $$ \text{AR} = \frac{0.005 - 0.0005}{0.005} \times 100 $$ $$ \text{AR} = \frac{0.0045}{0.005} \times 100 $$ $$ \text{AR} = 0.9 \times 100 = 90\% $$

**Interpretation:** 90% of the lung cancer cases among smokers can be directly attributed to their habit of smoking. This suggests the amount of disease that might be eliminated if the factor under study (smoking) could be controlled or eliminated.