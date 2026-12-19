---
status: pending
tags: []
subject: Pathology
topic: Environmental And Nutritional Diseases
up: 334
---

# Obseity

### Definition and Measurement
[[Obesity]] is a chronic metabolic disorder defined as an abnormal or excessive accumulation of body fat (adipose tissue) that is of sufficient magnitude to impair health. Generally, a body weight of 20% or more over the ideal weight for a given age, sex, and height is considered a health risk. 

In clinical practice, it is most commonly measured using the Body Mass Index (BMI), which is calculated as weight in kilograms divided by the square of height in meters ($kg/m^2$).

**Role of Fat Distribution**
The anatomical distribution of fat is as clinically significant as the total quantity. Central obesity (also called visceral obesity or abdominal obesity), where excess fat accumulates in the trunk, mesentery, and around internal viscera, is associated with a significantly higher risk for cardiovascular and metabolic diseases than the accumulation of subcutaneous fat in the extremities.

### Classification of Obesity
The [[World Health Organization#World Health Organization|World Health Organization]] ([[WHO]]) classification based on BMI is widely accepted:

| Classification | BMI ($kg/m^2$) |
| :--- | :--- |
| **Underweight** | < 18.5 |
| **Normal weight** | 18.5 – 24.9 |
| **Overweight** | 25.0 – 29.9 |
| **Class I Obesity** | 30.0 – 34.9 |
| **Class II Obesity** | 35.0 – 39.9 |
| **Class III (Extreme) Obesity** | ≥ 40.0 |

### Aetiology and Pathogenesis
The fundamental cause of obesity is a chronic imbalance where **caloric intake exceeds energy expenditure**. This imbalance is modulated by a complex interplay of genetic, environmental, and neurohumoral factors.

**1. Primary (Essential) Factors**
*   **Dietary Imbalance:** Diets high in carbohydrates and animal fats, combined with a sedentary lifestyle and lack of physical activity.
*   **Thermic Effect of Food:** Obese individuals often exhibit lower dietary-induced [[thermogenesis]] (the energy spent digesting and metabolizing food).

**2. Neurohumoral Mechanisms**
*   **[[Leptin]] Pathway:** Leptin is a key hormone secreted by adipocytes that signals the status of fat stores to the Adrenal Gland. It decreases appetite and increases energy expenditure by stimulating POMC/CART neurons and inhibiting NPY/AgRP neurons. In most common forms of obesity, there is a state of **leptin resistance** (blunted response despite high circulating leptin levels).
*   **Genetic Mutations:** Rare monogenic causes of massive obesity include mutations in the leptin gene (*LEP*), the leptin receptor, or the melanocortin receptor 4 gene (*MC4R*).
*   **Adiponectin:** An adipose-derived hormone that normally improves insulin sensitivity, suppresses cell proliferation, and promotes [[apoptosis]]. Levels of adiponectin are paradoxically *reduced* in obese individuals, contributing to insulin resistance and an increased risk of neoplasia.
*   **Gut Microbiome:** Alterations in the intestinal flora. The microbiota of obese individuals has been shown to harvest more energy from digested food compared to lean individuals.

**3. Secondary Causes**
Obesity can occasionally develop secondary to underlying endocrine or neurological conditions:
*   [[Physiology/Jignotes/Thyroid Gland/Hypothyroidism]]
*   [[Cushing syndrome]]
*   [[Insulinoma]]
*   Hypothalamic disorders

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of obesity, showing the interplay between excessive caloric intake, leptin resistance, altered gut microbiome, and decreased adiponectin leading to systemic complications.

### Morphologic Features
*   **Gross Appearance:** Increased adipose stores in the subcutaneous tissues, skeletal muscles, omentum, and around internal organs such as the kidneys and [[heart]].
*   **Microscopy:** The adipose tissue shows an increase in both the size of individual fat cells (**adipocyte hypertrophy**) and the absolute number of fat cells (**adipocyte hyperplasia**).
*   **Liver:** Often demonstrates macrovesicular steatosis (accumulation of large fat droplets displacing the hepatocyte nucleus).

### Clinical Consequences and Complications
Obesity is a major driver of global morbidity and mortality. It predisposes individuals to a wide array of systemic diseases:

**1. Metabolic and Endocrine Disorders**
*   **[[Metabolic Syndrome|Insulin Resistance]] and [[Type 2 Diabetes Mellitus]]:** Excess fatty acids and a proinflammatory state impair insulin receptor signaling.
*   **Metabolic Syndrome:** A cluster of conditions including central obesity, insulin resistance, hypertension, and dyslipidaemia.
*   **Dyslipidaemia:** Characterized by reduced [[High Density Lipoprotein|HDL cholesterol]], increased [[triglycerides]], and elevated [[Lipid Metabolism And Transport/Cholesterol\|LDL cholesterol]].

**2. Cardiovascular Diseases**
*   **[[Atherosclerosis]] and Ischaemic Heart Disease:** Accelerated by the combined effects of dyslipidaemia, hypertension, and a chronic proinflammatory state.
*   **[[Cardiovascular Diseases|Hypertension]]:** Linked to increased blood volume, sympathetic tone, and altered renal sodium handling.
*   **[[Deep Vein Thrombosis]] (DVT):** Increased risk due to venous stasis and a hypercoagulable state.

**3. Respiratory Disorders**
*   **Obesity Hypoventilation Syndrome (Pickwickian Syndrome):** Characterized by extreme obesity, [[sleep apnoea]], daytime somnolence, hypoxia, hypercapnia, and secondary polycythaemia. Over time, the chronic hypoxia can lead to pulmonary hypertension and cor pulmonale (right-sided heart failure).

**4. Gastrointestinal and Hepatobiliary Diseases**
*   **Nonalcoholic Fatty Liver Disease (NAFLD):** Ranges from simple steatosis to nonalcoholic steatohepatitis (NASH), which can progress to liver cirrhosis.
*   **[[Cholelithiasis]] (Gallstones):** Increased biliary excretion of cholesterol predisposes to the formation of cholesterol stones.
*   **[[Gastro-oesophageal reflux Disease|Gastroesophageal Reflux Disease]] (GERD)** and increased incidence of abdominal hernia.

**5. Neoplasia**
Obesity increases the risk of several cancers due to hyperinsulinaemia, decreased adiponectin, and a chronic proinflammatory state. 
*   Commonly associated cancers include colon cancer, [[breast cancer]] (especially postmenopausal, due to peripheral conversion of androgens to oestrogens in adipose tissue), [[endometrial cancer]], and prostate cancer.

**6. Musculoskeletal and Reproductive Disorders**
*   **[[Osteoarthritis]]:** Degenerative joint disease accelerated by excessive mechanical wear-and-tear on weight-bearing joints (e.g., knees, hips).
*   **[[Gout and Hyperuricemia|Gout]]:** Associated with hyperuricaemia.
*   **Reproductive Issues:** Polycystic ovarian disease ([[Polycystic Ovarian Syndrome#Polycystic Ovarian Syndrome|Polycystic Ovarian Syndrome]]), menstrual irregularities, and infertility.

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
