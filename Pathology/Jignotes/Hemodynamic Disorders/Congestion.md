---
status: pending
tags: []
subject: Pathology
topic: Hemodynamic Disorders
up: 71
---
# Congestion

### Definition and Pathophysiology of Congestion

Congestion (also known as passive hyperemia) is a passive hemodynamic process resulting from impaired venous outflow of blood from a tissue. This obstruction leads to an abnormal accumulation of blood within the local vasculature. 

Because the accumulated blood is venous and deoxygenated, the affected tissues take on a dusky, reddish-blue color known as [[Cyanosis in newborn|cyanosis]]. 

Prolonged impairment of venous return results in **chronic passive congestion**. This state leads to chronically inadequate tissue perfusion and [[hypoxia]], which subsequently causes ischemic tissue injury, parenchymal cell death, and eventual scarring or [[fibrosis]]. Furthermore, elevated intravascular pressure can cause local capillary rupture, leading to extravasation of red blood cells (microhemorrhages) and the subsequent accumulation of hemosiderin-laden macrophages.

> [!warning] Diagram Alert
> Flowchart demonstrating the sequence of events from impaired venous outflow to tissue hypoxia, capillary rupture, and subsequent fibrosis/hemosiderin deposition

---

### Classification of Congestion

Depending on the underlying cause, congestion can be classified as systemic or localized:
*   **Systemic Congestion:** Due to a central cardiovascular failure. For instance, [[left-sided heart failure]] causes pulmonary congestion, whereas [[right-sided heart failure]] causes congestion in the liver, spleen, and lower extremities.
*   **Local Congestion:** Due to isolated venous obstruction, such as from a deep venous thrombosis (DVT), external compression by tumors, or tight bandages.

---

### Hyperemia vs. Congestion

Although both terms describe an increased volume of blood in a particular tissue, their underlying mechanisms and clinical presentations differ significantly.

| Feature | [[Hyperemia]] | Congestion |
| :--- | :--- | :--- |
| **Mechanism** | Active process | Passive process |
| **Pathogenesis** | Arteriolar dilation leading to increased blood inflow | Impaired venous outflow leading to blood pooling |
| **Tissue Color** | Red (erythema) due to oxygenated blood | Dusky reddish-blue (cyanosis) due to deoxygenated hemoglobin |
| **Examples** | Exercising skeletal muscle, acute inflammation | Heart failure, isolated venous obstruction (DVT) |

---

### Organ-Specific Morphology of Chronic Venous Congestion (CVC)

#### 1. Chronic Venous Congestion of Lung (CVC Lung)
Typically results from elevated pulmonary venous pressure.
*   **Causes:** Left-sided heart failure, [[Heart Disease in Pregnancy#Mitral Stenosis|mitral stenosis]] (especially rheumatic).
*   **Gross Morphology:** The lungs become heavy, firm, and dark. The sectioned surface develops a rusty brown color, classically referred to as **brown induration** of the lungs.
*   **Microscopic Features:**
    *   Alveolar septa are widened and thickened due to interstitial edema and dilated, engorged capillaries.
    *   Rupture of capillaries leads to intra-alveolar hemorrhage. 
    *   Alveolar macrophages engulf the extravasated red blood cells and convert hemoglobin to hemosiderin. These distinctive cells are known as **heart failure cells** (siderophages).
    *   Over time, there is a progressive increase in fibrous connective tissue in the alveolar septa.

#### 2. Chronic Venous Congestion of Liver (CVC Liver)
The liver is highly vulnerable to passive congestion because the hepatic veins empty directly into the inferior vena cava just below the heart.
*   **Causes:** Right-sided heart failure (most common), constrictive pericarditis, tricuspid stenosis, or [[Budd-Chiari syndrome]] (hepatic vein thrombosis).
*   **Gross Morphology:** The liver is enlarged (congestive hepatomegaly) and tense. The cut surface exhibits an alternating pattern of dark and light areas, creating the classic **nutmeg liver** appearance. 
*   **Microscopic Features:**
    *   *Centrilobular Zones (Zone 3):* Since this area is at the distal end of the hepatic blood supply, it suffers the most severe hypoxia. It displays marked sinusoidal congestion, hemorrhage, and centrilobular necrosis (dark red-brown areas grossly).
    *   *Periportal Zones (Zone 1):* These hepatocytes are closer to the hepatic arterioles, so they are better oxygenated. They survive but undergo fatty change or steatosis (pale/yellow areas grossly).
    *   In long-standing, severe cases, centrilobular regions undergo fibrosis, culminating in **cardiac cirrhosis** (cardiac sclerosis).

> **Mnemonic for Nutmeg Liver Zones:**
> **C**entrilobular = **C**ongested, **C**yanotic, & ne**C**rotic.
> **P**eriportal = **P**ale & li**P**id (fatty change).

> [!warning] Diagram Alert
> Cross-section of a hepatic lobule highlighting the central vein with centrilobular necrosis/congestion vs. the periportal triad showing fatty change

#### 3. Chronic Venous Congestion of Spleen (CVC Spleen)
*   **Causes:** Right-sided heart failure, [[portal hypertension]] (most often secondary to hepatic cirrhosis).
*   **Gross Morphology:** The spleen becomes massively enlarged (**[[congestive splenomegaly]]**), firm, and tense with a thickened capsule. The cut surface oozes dark blood and may appear grey-tan.
*   **Microscopic Features:**
    *   Marked dilation and congestion of the splenic sinusoids.
    *   Fibrosis of the red pulp and thickening of the trabeculae.
    *   **[[Congestive Splenomegaly#Gamna-Gandy Bodies|Gamna-Gandy bodies]]** (siderofibrotic nodules): These are organized foci of old hemorrhage consisting of fibrous tissue, hemosiderin (Perl's stain positive), and calcium deposits (Von Kossa stain positive).
    *   *Clinical Consequence:* The enlarged spleen can trap and destroy blood cells, leading to [[Spleenomegaly and Hypersplenism#Hypersplenism|hypersplenism]] (manifesting as anemia, leukopenia, and thrombocytopenia).

#### 4. Chronic Venous Congestion of Kidney (CVC Kidney)
*   **Causes:** Systemic venous congestion (e.g., right heart failure).
*   **Gross Morphology:** Kidneys are slightly enlarged with a prominent, congested medulla.
*   **Microscopic Features:** Mild changes compared to other organs. Renal tubules may show degenerative changes like cloudy swelling and fatty change. Glomeruli may exhibit mild mesangial proliferation.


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
