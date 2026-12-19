---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 392
---

# Right-Sided Heart Failure

### Definition
Right-Sided Heart Failure is a pathophysiologic state where the right ventricle is unable to pump blood effectively into the [[pulmonary circulation]], leading to an accumulation of fluid upstream in the systemic venous circulation and portal venous circulation. 

### Etiology
The causes of Right-Sided Heart Failure can be divided into secondary causes (which are most common) and primary causes:

*   **Secondary to [[Left-Sided Heart Failure]]:** This is the most common cause. An increase in left atrial pressure and pulmonary venous pressure backwardly transmits to the pulmonary arterial system, resulting in [[pulmonary hypertension]]. This increases the afterload on the right ventricle, eventually leading to its failure.
*   **Cor Pulmonale:** Primary right heart failure caused by intrinsic pulmonary parenchymal diseases or pulmonary vascular disorders (e.g., chronic obstructive pulmonary disease, pulmonary embolism).
*   **Valvular Abnormalities:** Structural defects such as tricuspid stenosis, [[tricuspid regurgitation]], or pulmonary valvular abnormalities.
*   **Myocardial Disease:** Conditions affecting the right ventricle specifically, such as right ventricular infarction or arrhythmogenic right ventricular cardiomyopathy. 
*   **[[Carcinoid Heart Disease]]:** Leads to endocardial fibrosis and valvular lesions predominantly affecting the right side of the heart.

> [!warning] Diagram Alert
> flowchart showing the progression of left sided heart failure leading to pulmonary hypertension and subsequently right sided heart failure

### Pathogenesis
The primary pathophysiologic mechanism in Right-Sided Heart Failure involves the inability of the right ventricle to overcome the pulmonary vascular resistance or to contract effectively. This leads to two major hemodynamic consequences:
1.  **Systemic and Portal Venous Congestion:** Blood backs up into the systemic circulation (caval blood) and portal circulation, causing transudation of fluid into interstitial spaces and body cavities.
2.  **Reduced Cardiac Output:** Inadequate forward flow into the lungs ultimately reduces the blood returning to the left atrium, resulting in circulatory stagnation, cellular anoxia, and [[Cyanosis in newborn|cyanosis]].

### Morphologic Features
The morphologic changes in Right-Sided Heart Failure are primarily seen in organs upstream of the right heart due to severe venous congestion. 

#### Heart
*   **[[Hypertrophy]] and Dilation:** The right atrium and right ventricle are typically hypertrophied and dilated. 
*   In primary cases, specific structural defects like tricuspid valve deformities or endocardial fibrosis may be present.

#### Liver and Portal System
*   **Congestive Hepatomegaly:** The liver increases in size and weight due to passive congestion, which is most prominent around the central veins.
*   **Nutmeg Liver:** Grossly, the liver displays alternating congested, red-brown pericentral zones and relatively normal-colored, tan periportal regions.
*   **Centrilobular Necrosis:** In severe cases, especially with concurrent left-sided failure, severe hypoxia leads to necrosis of centrilobular hepatocytes.
*   **Cardiac Cirrhosis:** Long-standing, severe right-sided failure leads to central [[fibrosis]], eventually culminating in cardiac cirrhosis.

#### Spleen
*   **[[Congestive Splenomegaly]]:** Elevated pressure in the portal vein leads to splenic enlargement, which can subsequently cause platelet sequestration.

#### Gastrointestinal Tract
*   **Bowel Wall Edema:** Chronic congestion and [[edema]] of the [[intestinal mucosa]] occur. This can be severe enough to interfere with the absorption of nutrients and oral medications.

#### Subcutaneous Tissues and Body Cavities
*   **Peripheral Edema:** Accumulation of transudate in dependent parts of the body (e.g., pedal edema in ambulatory patients, presacral edema in bedridden patients).
*   **Effusions:** Fluid accumulation in serosal cavities, presenting as [[ascites]] (peritoneal cavity) and hydrothorax (pleural cavity).

### Clinical Features
The clinical presentation of Right-Sided Heart Failure is dominated by signs of systemic fluid overload rather than the respiratory distress typically seen in left-sided failure.

*   **Peripheral Pitting Edema:** Typically worsened by gravity.
*   **Visceral Congestion:** Manifests as right upper quadrant pain (due to stretched liver capsule), [[Chronic Liver Disease|hepatomegaly]], and ascites.
*   **Gastrointestinal Symptoms:** Anorexia, nausea, and weight loss (or masked weight gain due to fluid) secondary to gastrointestinal edema.
*   **Jugular Venous Distension:** Engorgement of neck veins due to elevated central venous pressure.
*   **Cyanosis and Cold Extremities:** Due to reduced [[cardiac output]] and severe circulatory stagnation.

### Summary Tables

#### Table 1: Contrasting Features of Right vs. Left Sided Heart Failure
| Feature | Right-Sided Heart Failure | Left-Sided Heart Failure |
| :--- | :--- | :--- |
| **Primary Underlying Causes** | Left-sided failure, Cor Pulmonale, Tricuspid Valve Disease | [[Ischemic Heart Disease]], [[Systemic Hypertension]], [[Aortic Valve Disease]] |
| **Major Hemodynamic Effect** | Systemic and Portal Venous Congestion | Pulmonary Congestion and Systemic Hypoperfusion |
| **Key Clinical Symptoms** | Peripheral edema, Right upper quadrant pain, Ascites | Dyspnea, Orthopnea, Paroxysmal nocturnal dyspnea |
| **Primary Organ Manifestations** | Nutmeg liver, Congestive splenomegaly, Dependent edema | [[Hemodynamic Pulmonary Edema\|Pulmonary edema]], Heart failure cells in alveoli |

#### Table 2: Morphologic Impact of Right-Sided Heart Failure by Organ System
| Organ System | Major Pathologic Finding | Pathophysiologic Consequence |
| :--- | :--- | :--- |
| **Liver** | Congestive hepatomegaly, Nutmeg liver, Centrilobular necrosis | Cardiac cirrhosis, Impaired liver function |
| **Spleen** | Congestive splenomegaly | [[Spleenomegaly and Hypersplenism#Hypersplenism\|Hypersplenism]], Platelet sequestration |
| **GI Tract** | Bowel wall edema | Impaired nutrient and drug absorption |
| **Subcutaneous Tissues** | Dependent edema | Anasarca in extreme cases |

### Helpful Mnemonic
To remember the core clinical signs and pathogenesis of Right-Sided Heart Failure, remember the word **RIGHT**:
*   **R**ight ventricular hypertrophy/dilation
*   **I**ncreased Jugular Venous Pressure (JVP)
*   **G**astrointestinal congestion (anorexia, malabsorption, bowel edema)
*   **H**epatomegaly & splenomegaly (Nutmeg liver)
*   **T**issue edema (Peripheral pitting edema and ascites)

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
