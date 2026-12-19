---
status: pending
tags: []
subject: Pathology
topic: Liver And Gall Bladder
up: 639
---

# Hereditary Hyperbillirubinemia

### Hereditary Hyperbilirubinemias

Hereditary hyperbilirubinemia represents a group of genetic disorders characterized by abnormal [[bilirubin metabolism]], leading to elevated levels of either [[Bilirubin Metabolism\|unconjugated bilirubin]] or [[Conjugated Billirubin#Conjugated Bilirubin|conjugated bilirubin]] in the blood without secondary features of [[Chronic Liver Disease|liver disease]] or hemolysis. 

These disorders are broadly classified based on the predominant type of [[Hereditary Hyperbillirubinemia|hyperbilirubinemia]] into two main categories:

#### 1. Predominantly Unconjugated Hyperbilirubinemias
These disorders result from either defective hepatic uptake of bilirubin from the blood or defective conjugation within the hepatocytes due to deficiencies in the UGT1A1 enzyme (Uridine diphosphate-glucuronyltransferase).

*   **Gilbert Syndrome**
    *   **Inheritance:** Autosomal dominant (some variants exhibit autosomal recessive patterns).
    *   **Pathogenesis:** Characterized by a mild deficiency of the UGT1A1 enzyme (activity is reduced to 10–35% of normal) and a defective hepatic uptake of bilirubin. 
    *   **Clinical Features:** The most common cause of unconjugated hyperbilirubinemia (affecting ~5% of the population). It is a benign condition. [[Jaundice]] is mild (< 5 mg/dL), fluctuating, and may go unnoticed for years. It is typically provoked by stressors such as fasting, intercurrent illness, or physical exertion.
    *   **Laboratory Diagnosis:** Mildly elevated [[Bilirubin|serum bilirubin]] is the sole abnormality; other [[liver function tests]] are completely normal.

*   **Crigler-Najjar Syndrome Type 1**
    *   **Inheritance:** Autosomal recessive.
    *   **Pathogenesis:** Complete absence of UGT1A1 enzyme activity. 
    *   **Clinical Features:** Represents a severe, life-threatening condition. Patients present with marked jaundice (serum bilirubin > 20 mg/dL) shortly after birth. It rapidly progresses to [[Pre-Hepatic Jaundice|kernicterus]] (bilirubin encephalopathy) and is usually fatal in infancy if a liver transplantation is not performed.

*   **Crigler-Najjar Syndrome Type 2**
    *   **Inheritance:** Autosomal dominant.
    *   **Pathogenesis:** Partial/severe deficiency of the UGT1A1 enzyme (but not complete absence).
    *   **Clinical Features:** Causes mild to moderate jaundice (< 20 mg/dL). The risk of neurological damage (kernicterus) is significantly lower. 
    *   **Treatment Note:** Responds well to phenobarbital, which induces the remaining glucuronyl transferase activity.

#### 2. Predominantly Conjugated Hyperbilirubinemias
These disorders result from impaired excretion of conjugated bilirubin from the hepatocytes into the biliary canaliculi.

*   **[[Dubin-Johnson Syndrome]]**
    *   **Inheritance:** Autosomal recessive.
    *   **Pathogenesis:** Defect in the canalicular transport protein responsible for the excretion of conjugated bilirubin into the [[bile]]. 
    *   **Clinical Features:** Presents as a mild, asymptomatic conjugated hyperbilirubinemia (< 5 mg/dL). 
    *   **Morphology:** The liver is grossly black or dark brown due to the intracellular accumulation of epinephrine metabolites (a melanin-like pigment) in the lysosomes of hepatocytes.

*   **[[Rotor Syndrome]]**
    *   **Inheritance:** Autosomal recessive.
    *   **Pathogenesis:** Defective hepatic uptake and intracellular storage/excretion of conjugated bilirubin.
    *   **Clinical Features:** Presents similarly to Dubin-Johnson syndrome with mild jaundice (< 5 mg/dL).
    *   **Morphology:** Unlike Dubin-Johnson, the liver in Rotor syndrome has a normal appearance without any abnormal pigment accumulation.

---

### Summary of Hereditary Non-hemolytic Hyperbilirubinemias

| Feature | Gilbert Syndrome | Crigler-Najjar Syndrome Type 1 | Crigler-Najjar Syndrome Type 2 | Dubin-Johnson Syndrome | Rotor Syndrome |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Inheritance** | Autosomal dominant | Autosomal recessive | Autosomal dominant | Autosomal recessive | Autosomal recessive |
| **Bilirubin Type** | Unconjugated | Unconjugated | Unconjugated | Conjugated | Conjugated |
| **Intensity of Jaundice** | Mild (< 5 mg/dL) | Marked (> 20 mg/dL) | Mild to moderate (< 20 mg/dL) | Mild (< 5 mg/dL) | Mild (< 5 mg/dL) |
| **Enzyme Defect** | Partial UGT1A1 (~10-35%) | Complete absent UGT1A1 | Severe decrease UGT1A1 | Canalicular excretion defect | Uptake/excretion defect |
| **Liver Morphology**| Normal | Normal | Normal | **Black pigmented liver** | Normal |

---

> [!warning] Diagram Alert
> flowchart showing normal bilirubin metabolism (hepatic uptake, conjugation, and biliary excretion) with specific markers indicating the exact sites of enzymatic and transport defects for Gilbert, Crigler-Najjar, Dubin-Johnson, and Rotor syndromes

---

### High-Yield Mnemonics

> **Unconjugated vs. Conjugated Breakdown:**
> *   **G**ilbert's and **C**rigler-Najjar = **U**nconjugated (GC-U)
> *   **D**ubin-Johnson and **R**otor = **C**onjugated (DR-C)

> **Disease Severity & Liver Color:**
> *   **G**ilbert is **G**ood (Benign, mild jaundice).
> *   **C**rigler-Najjar is **C**ritical (Fatal kernicterus in Type 1).
> *   **D**ubin-**J**ohnson = **D**ark **J**ug (Liver is grossly black/dark brown).
> *   **R**otor = **R**egular (Liver color remains regular/normal).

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
