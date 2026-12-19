---
status: pending
tags: []
subject: Pathology
topic: Liver And Gall Bladder
up: 635
---


# Non-Alcoholic Fatty Liver Disease (NAFLD)

Non-Alcoholic Fatty Liver Disease (NAFLD) encompasses a group of clinical and pathological disorders that closely resemble [[Alcoholic Liver Disease]] but occur in patients without significant exposure to alcohol or other known hepatic insults. It is fundamentally considered a diagnosis of exclusion.

### Etiology and Risk Factors
The development of Non-Alcoholic Fatty Liver Disease is strongly tied to metabolic dysregulation. The most important clinical risk factors include:
*   **[[Obesity]]**
*   **Type II Diabetes Mellitus**
*   **[[Hyperlipidemia]]**

These factors collectively contribute to the [[Metabolic Syndrome]], which is the primary systemic driver for NAFLD.

*Mnemonic to remember NAFLD Risk Factors:* **MODH**
*   **M**etabolic syndrome
*   **O**besity
*   **D**iabetes (Type II)
*   **H**yperlipidemia

### Pathogenesis
The core mechanism involves a complex interplay between metabolic imbalance, cellular stress, and progressive inflammation.
1.  **Insulin Resistance**: This primary metabolic defect leads to an increased accumulation of lipids within the Hepatocytes, a condition known as Hepatic Steatosis.
2.  **Altered Lipid Hormones**: The excess lipid formed is dysfunctional, leading to a decreased production of the protective lipid hormone **Adiponectin**.
3.  **Cytokine Release**: Simultaneously, there is a notable increase in pro-inflammatory cytokines, specifically **Interleukin-6** (IL-6) and **Tumor Necrosis Factor-alpha** (TNF-a).
4.  **Cellular Injury**: The combination of fat-laden Hepatocytes and an inflammatory microenvironment predisposes the cells to **[[Apoptosis]]** and **Oxidative Injury**.
5.  **Progression**: This continuous oxidative stress and cellular death are responsible for progressive **Hepatocellular Necrosis** and associated inflammation, defining the transition into Nonalcoholic Steatohepatitis (NASH).

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of non-alcoholic fatty liver disease from insulin resistance to steatosis and subsequent inflammation

### Morphological and Histopathological Features
Microscopically, the features of Nonalcoholic Steatohepatitis (NASH) mimic those of alcoholic steatohepatitis but with several subtle, distinct variations.
*   **Fatty Change**: Manifests as microvesicular or macrovesicular steatosis within the Hepatocytes.
*   **Mallory-Denk Bodies** (Mallory hyaline): Dense, eosinophilic inclusions of intermediate filaments present in the perinuclear zone of hepatocytes; however, they are *less prominent* in NASH compared to alcoholic liver disease.
*   **Inflammatory Infiltrate**: The cellular infiltrate is predominantly composed of **[[Monocytes]]**, contrasting sharply with the neutrophil-predominant infiltrate seen in alcoholic liver injury.

*Mnemonic to remember conditions showing Mallory-Denk Bodies (Mallory Hyaline):* **New Indian WATCH**
*   **N**ew: **N**on-alcoholic steatohepatitis (NASH)
*   **Indian**: **I**ndian childhood cirrhosis
*   **W**ilson's disease
*   **A**lcoholic liver disease (Most common)
*   **T**umor ([[Hepatocellular Carcinoma]])
*   **C**irrhosis (Primary biliary cirrhosis)
*   **H**yperplasia (Focal nodular hyperplasia)

### Clinical Features and Laboratory Diagnosis
*   **Clinical Presentation**: The majority of patients are asymptomatic or present with vague right upper quadrant discomfort. Hepatomegaly may be noted on examination.
*   **Liver Enzymes**:
    *   Mild elevations (1 to 3 times normal) of [[Alanine transaminase|Alanine Aminotransferase]] (ALT) and [[Aspartate transaminase|Aspartate Aminotransferase]] (AST) can be observed.
    *   Classically, **ALT > AST** in NAFLD/NASH, yielding an **AST/ALT ratio of < 1**. This is a vital diagnostic clue to differentiate it from alcoholic liver disease.

### Differential Diagnosis: NASH vs. ALD
Distinguishing NASH from Alcoholic Liver Disease (ALD) relies on accurate history-taking and key pathological/laboratory differences.

| Feature | Alcoholic Liver Disease (ALD) | Nonalcoholic Steatohepatitis (NASH) |
| :--- | :--- | :--- |
| **History of Alcohol Intake** | Present | Absent |
| **Primary Risk Factors** | Malnutrition, Vitamin deficiency | Obesity, Type II DM, Hyperlipidemia |
| **Mallory-Denk Bodies** | More prominent | Less prominent |
| **Prominent Inflammatory Cells** | Neutrophils | Monocytes |
| **AST/ALT Ratio** | > 2 | < 1 |

### Complications and Sequelae
If the underlying metabolic abnormalities are not managed, the chronic inflammation and hepatocyte injury in NAFLD can progress to advanced liver pathologies:
*   **[[Chronic Liver Disease|Cirrhosis]]**: Progressive fibrosis leading to end-stage liver disease characterized by bridging fibrous septae and regenerating nodules.
*   **[[Cholangiocarcinoma]]**: NAFLD has been established as a risk factor for the development of malignancies arising from the biliary tree.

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
