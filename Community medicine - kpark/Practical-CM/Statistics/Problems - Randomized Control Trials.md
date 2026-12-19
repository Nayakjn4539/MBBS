# Problem 1
1000 nurses working in AIDS clinics across Africa reported needlestick exposures in the year 1998. 500 of these nurses were randomly allocated into the intervention group which received antiretroviral medications as Post- Exposure Prophylaxis (PEP), while the other 500 were not given any intervention. All the nurses were followed for 6 months; HIV antibody testing at 6 months revealed 8 positives among those who received PEP and 50 positives among those who did not receive PEP. 
A. What type of study design is this? Justify your answer 
B. Construct a 2x2 table for the above data 
C. Calculate Relative Risk, Absolute Risk Reduction and Number Needed to Treat 
D. What is your interpretation of the results?
<u>ANSWER</u>
## Question A: Study Design
This is a **Randomized Controlled Trial (RCT)**.

**Justification:** The key defining feature of this study design is the random allocation of participants (nurses with needlestick exposures) into two distinct groups: an experimental intervention group receiving the treatment (PEP) and a reference or control group receiving no intervention. Following this random assignment, both groups were followed prospectively over a period of 6 months to assess and compare the incidence of the outcome (HIV seroconversion). Because the investigator deliberately intervened by assigning the treatment using a random process rather than merely observing exposures occurring naturally, it is classified as an experimental study, specifically an RCT.

## Question B: 2x2 Table

|Group|HIV Positive (Disease +)|HIV Negative (Disease -)|Total|
|---|---|---|---|
|**PEP (Intervention)**|8|492|500|
|**No PEP (Control)**|50|450|500|
|**Total**|58|942|1000|

## Question C: Calculations

First, let us define the incidence in both groups: Incidence in the exposed/intervention group ($I_e$): $$ I_e = \frac{8}{500} = 0.016 $$

Incidence in the unexposed/control group ($I_o$): $$ I_o = \frac{50}{500} = 0.10 $$

**1. Relative Risk (RR)** Relative risk compares the incidence of the disease among the treated/exposed group to the incidence among the untreated/unexposed group. $$ RR = \frac{I_e}{I_o} $$ $$ RR = \frac{0.016}{0.10} = 0.16 $$

**2. Absolute Risk Reduction (ARR)** Absolute Risk Reduction (also known as Attributable Risk) describes the absolute difference in disease incidence between the untreated (control) group and the treated group. $$ ARR = I_o - I_e $$ $$ ARR = 0.10 - 0.016 = 0.084 $$ _(This can also be expressed as 8.4%)._

**3. Number Needed to Treat (NNT)** The Number Needed to Treat estimates how many individuals must receive the intervention to prevent one additional adverse outcome. $$ NNT = \frac{1}{\vert ARR \vert} $$ $$ NNT = \frac{1}{0.084} = 11.9 $$ _(This is typically rounded up to 12 people)._

## Question D: Interpretation of Results

Based on the calculated metrics, the results of the trial can be interpreted as follows:

- **Relative Risk (RR):** An RR of 0.16 means that the risk of HIV seroconversion among nurses who received PEP is only 0.16 times that of the nurses who did not receive the medication. Stated differently, administering PEP reduces the relative risk of HIV infection by 84% compared to no intervention.
- **Absolute Risk Reduction (ARR):** The ARR of 0.084 means that providing PEP to the exposed nurses reduces the absolute incidence of HIV infection by 8.4 cases per 100 person-exposures. The intervention actively prevented 8.4% of the exposed population from developing the disease.
- **Number Needed to Treat (NNT):** An NNT of 12 indicates that a clinic needs to administer PEP to exactly 12 needlestick-exposed nurses in order to successfully prevent 1 additional case of HIV infection.

# Problem 2
For an open label randomized controlled study, 262 and 138 patients with Type 2 Diabetes were enrolled in the ‘novel therapy group’ and the ‘usual care’ groups, respectively. Novel therapy included diet modification, supervised physical activity and pharmacotherapy whereas usual care included health education and pharmacotherapy alone. After 2 years, HbA1c was found to be in ‘good control' among 140 participants in the novel therapy group and in 42 participants in the usual care group. 
A. Construct a 2x2 table for the above data 
B. Calculate Relative risk and Absolute Risk Reduction 
C. What is your interpretation of the results? 
D. Why was an open label design chosen instead of a blinded design?
<u>ANSWER</u>
## A. Construction of the 2x2 Table

In a randomized controlled trial (RCT), the data can be organized into a standard 2x2 contingency table to compare the outcomes between the experimental group (exposed to novel therapy) and the reference group (unexposed/usual care). The outcome of interest here is "good HbA1c control" versus "poor HbA1c control".

| Intervention Group          | Good HbA1c Control (Outcome +) | Poor HbA1c Control (Outcome -) | Total |
| --------------------------- | ------------------------------ | ------------------------------ | ----- |
| **Novel Therapy (Exposed)** | 140                            | 122                            | 262   |
| **Usual Care (Unexposed)**  | 42                             | 96                             | 138   |
| **Total**                   | 182                            | 218                            | 400   |

## B. Calculation of Relative Risk and Absolute Risk Reduction

To perform standard risk reduction calculations, it is often helpful to define the "adverse outcome" or "risk" as the failure to achieve the goal (i.e., poor HbA1c control). However, calculations can be framed around the positive outcome (good control) as well.

Let $I_{exp}$ be the incidence of the outcome in the exposed (Novel Therapy) group, and $I_{unexp}$ be the incidence of the outcome in the unexposed (Usual Care) group.

**1. Incidence of Good Control:** $$ I_{exp} = \frac{140}{262} = 0.534 \text{ (or } 53.4\% \text{)} $$ $$ I_{unexp} = \frac{42}{138} = 0.304 \text{ (or } 30.4\% \text{)} $$

**2. Relative Risk (RR) for Good Control:** Relative Risk is the ratio of the incidence of the outcome among the exposed to the incidence among the non-exposed.

$$ RR = \frac{I_{exp}}{I_{unexp}} $$ $$ RR = \frac{0.534}{0.304} = 1.756 $$

_(Note: If calculated for the adverse outcome of "poor control", the $RR = 0.465 / 0.695 = 0.669$, meaning a 33% relative risk reduction of poor control)._

**3. Absolute Risk Reduction (ARR):** Absolute Risk Reduction (also known as the risk difference or attributable risk) describes the absolute difference in outcomes between the two groups.

$$ ARR = I_{exp} - I_{unexp} $$ $$ ARR = 0.534 - 0.304 = 0.230 \text{ (or } 23\% \text{)} $$

## C. Interpretation of the Results

- **Relative Risk (RR = 1.76):** The patients in the novel therapy group are 1.76 times more likely to achieve good HbA1c control compared to those receiving usual care. Because the RR is greater than 1, it demonstrates a positive association between the novel therapy and achieving good glycemic control.
- **Absolute Risk Reduction (ARR = 23%):** The novel therapy leads to an absolute increase of 23% in achieving good HbA1c control (or a 23% absolute reduction in poor control) compared to usual care alone.
- **Number Needed to Treat (NNT):** We can also calculate the NNT from the ARR to estimate the clinical impact.

$$ NNT = \frac{1}{ARR} = \frac{1}{0.23} = 4.34 $$

**Clinical Inference:** You would need to treat approximately 5 patients with the novel therapy (diet modification and supervised physical activity alongside pharmacotherapy) instead of usual care to achieve one additional patient with good HbA1c control.

## D. Choice of an Open-Label Design Instead of a Blinded Design

Blinding is a procedure used in clinical trials to prevent participants and investigators from knowing which intervention is being administered, which minimizes subject and observer bias.

However, an open-label design (an open trial without blinding) was chosen for this study because it is practically impossible to blind the participants or the providers to the assigned intervention. The "novel therapy" involves lifestyle modifications, specifically **diet modification and supervised physical activity**. As stated in the epidemiological principles for randomized trials, it is not possible to blind participants to the identity of treatments when the interventions involve active behavioral changes like exercise programs, diet counseling, or surgical procedures. Participants will inherently know whether they are engaging in supervised exercise or simply receiving routine health education.

# Problem 3
A field trial of an inhalation (aerosol based) Measles vaccine was conducted. The table shows the number of children who had measles during the follow up period. 

| Vaccinated group | Unvaccinated group | Total |
| ---------------- | ------------------ | ----- |
| Yes              | 42                 | 558   |
| No               | 128                | 272   |
| Total            | 170                | 830   |
A. What is the test to compare the prevalence among vaccinated and unvaccinated groups? 
B. Calculate the protective efficacy of the vaccine
<u>ANSWER</u>
## Part A: Statistical Test for Comparison

To compare the incidence or prevalence of a disease between two distinct categorical groups (such as vaccinated versus unvaccinated individuals), the most appropriate statistical test is the **Chi-square test** ($\chi^2$ test).

The Chi-square test is a non-parametric test of significance used to determine if there is a statistically significant association between two qualitative variables (in this case, vaccination status and the occurrence of measles). It evaluates the null hypothesis that the attack rates in both groups are equal by comparing the observed cases to the expected cases.

Alternatively, since the sample sizes in both groups are large (>30), the **Standard error of difference between two proportions (Z-test)** can also be applied to find if the observed difference between the two proportions is statistically significant.

Based on the provided data, we can arrange the 2x2 contingency table as follows to facilitate the analysis:

|Disease Status (Measles)|Vaccinated Group|Unvaccinated Group|Total|
|---|---|---|---|
|**Yes**|42|558|600|
|**No**|128|272|400|
|**Total**|170|830|1000|
## Part B: Calculation of Protective Efficacy of the Vaccine
Vaccine efficacy is calculated by comparing the attack rate (incidence) of the disease in the unvaccinated group against the attack rate in the vaccinated group.

The formula for Vaccine Efficacy is:

$$ \text{Vaccine Efficacy} = \frac{AR_u - AR_v}{AR_u} \times 100 $$

Where:

- $AR_u$ = Attack Rate (Incidence) in the unvaccinated group
- $AR_v$ = Attack Rate (Incidence) in the vaccinated group

**Step 1: Calculate the Attack Rate in the Vaccinated Group ($AR_v$)** The attack rate is the number of new cases divided by the total population at risk in that group.

$$ AR_v = \frac{42}{170} = 0.2470 $$ The incidence in the vaccinated group is 24.70%.

**Step 2: Calculate the Attack Rate in the Unvaccinated Group ($AR_u$)**

$$ AR_u = \frac{558}{830} = 0.6722 $$ The incidence in the unvaccinated group is 67.22%.

**Step 3: Calculate the Vaccine Efficacy** Substitute the calculated attack rates into the vaccine efficacy formula:

$$ \text{Vaccine Efficacy} = \frac{0.6722 - 0.2470}{0.6722} \times 100 $$

$$ \text{Vaccine Efficacy} = \frac{0.4252}{0.6722} \times 100 $$

$$ \text{Vaccine Efficacy} = 63.25\% $$

**Conclusion:** The protective efficacy of the inhalation measles vaccine in this field trial is 63.25%.

# Problem 4
 A new oral vaccine trial was conducted for the prevention of a disease. Among 2000 children who took part in the study, 950 children received the oral vaccine and 1050 received a placebo. After a specific period of follow up, it was found that 150 children developed disease among the vaccinated group while 250 children developed disease among the placebo group. Calculate the vaccine efficacy. 
<u>ANSWER</u>
To evaluate the efficacy of the new oral vaccine, we must compare the incidence (attack rate) of the disease in the vaccinated group against the incidence in the unvaccinated (placebo) group. Vaccine efficacy measures the relative reduction in the incidence of a disease among those vaccinated compared to the incidence among those who did not receive the vaccine.

Here is the data summarized from the clinical trial:

|Group|Total Subjects ($N$)|Developed Disease (Cases)|Did Not Develop Disease|
|---|---|---|---|
|Vaccinated|950|150|800|
|Unvaccinated (Placebo)|1050|250|800|

## Step 1: Formula for Vaccine Efficacy

The formula for calculating Vaccine Efficacy ($VE$) is derived from the difference in attack rates between the two groups. The attack rate is the number of new cases divided by the total population at risk during the specified time interval.

The formula is:

$$ VE = \frac{AR_{u} - AR_{v}}{AR_{u}} \times 100 $$

Where:

- $AR_u$ = Attack rate (incidence) in the unvaccinated group
- $AR_v$ = Attack rate (incidence) in the vaccinated group

## Step 2: Calculate the Attack Rates

First, calculate the Attack Rate for the unvaccinated (placebo) group ($AR_u$). This is the number of children who developed the disease divided by the total number of children who received the placebo:

$$ AR_{u} = \frac{250}{1050} = 0.2381 $$

Next, calculate the Attack Rate for the vaccinated group ($AR_v$). This is the number of children who developed the disease divided by the total number of children who received the vaccine:

$$ AR_{v} = \frac{150}{950} = 0.1579 $$

## Step 3: Calculate Vaccine Efficacy

Now, substitute the calculated attack rates into the vaccine efficacy formula to determine the relative reduction in disease incidence:

$$ VE = \frac{0.2381 - 0.1579}{0.2381} \times 100 $$

$$ VE = \frac{0.0802}{0.2381} \times 100 $$

$$ VE \approx 33.68\% $$

## Conclusion

The vaccine efficacy for the new oral vaccine in this trial is approximately 33.68%. This indicates that receiving the vaccine reduces the risk of developing the disease by 33.68% compared to taking a placebo.