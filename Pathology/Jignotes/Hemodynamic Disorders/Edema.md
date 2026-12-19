---
status: pending
tags: []
subject: Pathology
topic: Hemodynamic Disorders
up: 68
---

# Edema

### Pathophysiology of Edema

Edema is defined as the abnormal accumulation of fluid in the interstitial tissue spaces or body cavities. When fluid accumulates within a body cavity, it is specifically termed an [[effusion]]. Severe, generalized edema involving profound subcutaneous tissue swelling is termed anasarca. 

Under normal physiologic conditions, the tendency of vascular hydrostatic pressure to push water and salts out of capillaries is nearly balanced by the tendency of plasma colloid osmotic pressure to pull them back. A disruption in this balance results in increased movement of fluid out of vessels, and if the net rate of fluid movement exceeds the rate of [[Tumors of Hypopharynx#Lymphatic Drainage|lymphatic drainage]], fluid accumulates in the tissues.

#### Types of Edema Fluid

Based on the protein content and underlying mechanism, edema fluid is classified into two major categories: transudate and exudate.

| Feature | Transudate | Exudate |
| :--- | :--- | :--- |
| **Pathogenesis** | Non-inflammatory (due to altered hemodynamic forces) | Inflammatory (due to increased vascular permeability) |
| **Protein Content** | Low (protein-poor) | High (protein-rich) |
| **Specific Gravity** | Low (< 1.012) | High (> 1.020) |
| **Cellular Content** | Few to no cells | Many inflammatory cells |

---

### Aetiology and Mechanisms of Edema

**Mnemonic:** **POWER** can be used to remember the major mechanisms causing edema:
*   **P**ermeability of vessels increased
*   **O**ncotic pressure decreased
*   **W**ater and Sodium retention
*   **E**levated hydrostatic pressure
*   **R**estricted lymphatic flow

#### 1. Elevated Hydrostatic Pressure
Increased vascular hydrostatic pressure pushes fluid out of the capillary bed. This is most commonly caused by disorders that impair venous return.
*   **Systemic causes:** Congestive heart failure, constrictive pericarditis.
*   **Localized causes:** [[Deep vein thrombosis]], external pressure (e.g., from a neoplasm or mass), prolonged dependency of lower extremities.
*   **Arteriolar Dilation:** Can also increase local hydrostatic pressure (e.g., exposure to heat, neurohumoral dysregulation).

#### 2. Reduced Plasma Osmotic Pressure (Hypoproteinemia)
A decrease in [[Albumin|plasma albumin]] levels diminishes the colloid osmotic pressure, leading to a failure to pull fluid back into the vasculature.
*   **Increased Loss:** [[General Medicine/Jignotes/Renal/Nephrotic Syndrome]] (a protein-losing glomerulopathy), protein-losing gastroenteropathy.
*   **Decreased Synthesis:** Liver cirrhosis (diffuse hepatic fibrosis impairs albumin synthesis), severe [[Immunization during illness#Malnutrition|malnutrition]] (e.g., [[Kwashiorkor]]).

#### 3. Sodium and Water Retention
Primary retention of sodium (and obligate water) leads to increased intravascular volume (raising hydrostatic pressure) and simultaneous dilution of plasma proteins (lowering osmotic pressure).
*   **Causes:** [[Acute renal failure]], poststreptococcal glomerulonephritis.

#### 4. Lymphatic Obstruction (Lymphedema)
Impaired lymphatic drainage prevents the normal return of interstitial fluid to the bloodstream, causing localized [[lymphedema]].
*   **Infections:** [[National Health Mission|Filariasis]] (parasitic infection leading to extensive lymphatic fibrosis and [[elephantiasis]]).
*   **Neoplastic:** Tumors obstructing lymphatic channels.
*   **Iatrogenic:** Post-surgical (e.g., axillary lymph node clearance in [[breast cancer]]) or post-radiation therapy.

#### 5. Increased Vascular Permeability
Endothelial damage permits protein-rich fluid to escape into the interstitium.
*   **Causes:** [[Acute inflammation]], [[chronic inflammation]], [[angiogenesis]], and extensive burns.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of systemic edema, detailing the cyclical nature of heart failure, renal hypoperfusion, renin-angiotensin-aldosterone axis activation, and subsequent sodium/water retention

---

### Morphology of Edema

*   **Gross Features:** Edema is most commonly observed in subcutaneous tissues, the lungs, and the brain. 
    *   **Dependent Edema:** Distribution influenced by gravity (e.g., accumulates in the legs when standing, or the sacrum when recumbent).
    *   **Pitting Edema:** Finger pressure applied over the markedly swollen subcutaneous tissue displaces the [[Chemical acid-base buffer systems|interstitial fluid]], leaving a temporary focal depression.
*   **Microscopic Features:** Recognized by clearing and separation of the [[Pathogenesis of Atherosclerosis|extracellular matrix]] and subtle cellular swelling.

---

### Important Clinical Types and Consequences

#### 1. Subcutaneous Edema
*   Serves as an important clinical harbinger of underlying cardiac disease or renal disease.
*   Severe forms can impair local [[Wound Healing and Tissue repair|wound healing]] and delay the clearance of infections.

#### 2. Pulmonary Edema
*   **Pathogenesis:** Frequently caused by left ventricular failure, renal failure, [[acute respiratory distress syndrome]] (ARDS), and pulmonary infections.
*   **Morphology/Effects:** Fluid accumulates in the pulmonary interstitium and alveolar spaces. This severely impedes gas exchange (causing hypoxemia) and establishes a favorable culture medium for superimposed bacterial infections.
*   Often exacerbated by accompanying [[pleural effusions]] which further compress the pulmonary parenchyma.

#### 3. Cerebral Edema (Brain Edema)
*   **Pathogenesis:** Can be localized (e.g., adjacent to a [[brain abscess]], intracranial neoplasm, or [[Head Injury Cerebral Contusion and Concussion#Cerebral Contusion|cerebral contusion]]) or generalized (e.g., following extensive head trauma or hypoxic injury).
*   **Morphology:** The brain is grossly swollen; the cerebral sulci are narrowed, and the cerebral gyri are flattened against the rigid skull vault.
*   **Consequences:** Life-threatening. Extreme swelling can force the brain substance to herniate (e.g., tonsillar herniation through the foramen magnum), compressing the brain stem vascular supply and medullary respiratory centers, leading directly to death.

---

### Clinical Differentiation: Cardiac vs. Renal Edema

| Feature | Cardiac Edema | Renal Edema |
| :--- | :--- | :--- |
| **Pathophysiology** | Reduced cardiac output $\rightarrow$ Hypoperfusion $\rightarrow$ Activation of RAAS $\rightarrow$ Fluid retention. Also driven by elevated central venous pressure. | Glomerular damage causing massive proteinuria (e.g., nephrotic syndrome) $\rightarrow$ Hypoalbuminemia, or primary sodium/water retention. |
| **Initial Location** | Dependent edema (e.g., ankles, feet, or sacrum in bedridden patients). | Tends to start in loose connective tissues (e.g., periorbital edema, face, and eyelids). |
| **Associated Signs** | Elevated jugular venous pressure, dyspnea, cyanosis. | Normal/low venous pressure, [[proteinuria]], [[hematuria]]. |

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
