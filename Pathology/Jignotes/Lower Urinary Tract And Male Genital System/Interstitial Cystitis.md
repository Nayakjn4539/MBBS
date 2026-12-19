---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 739
---

# Interstitial Cystitis
(Also known as Hunner's cystitis or Painful Bladder Syndrome)

*Pathologist's Disclaimer: Please note that detailed pathophysiology, clinical features, and specific histopathology for Interstitial Cystitis outlined below are not explicitly covered in the provided source materials and are drawn from general medical knowledge to provide a comprehensive and exam-ready note. You may want to independently verify this specific outside information. The sources do refer to the related topics of [[acute cystitis]], [[chronic cystitis]], and index Hunner's cystitis.*

### Definition & Overview
Interstitial cystitis (IC) is a chronic, severely debilitating, non-infectious inflammatory condition of the [[urinary bladder]]. It is characterized by intense pelvic pain, urinary frequency, and urgency, predominantly affecting women. Because it is often diagnosed based on symptom complexes when other causes are ruled out, it is frequently grouped under the broader term Painful Bladder Syndrome (PBS).

### Etiology & Pathogenesis
The exact etiology of Interstitial cystitis remains elusive, making it a diagnosis of exclusion. Several pathophysiological mechanisms are hypothesized to contribute to the disease:
*   **Defective Urothelial Barrier:** A disruption or thinning of the protective glycosaminoglycan layer (GAG layer) on the surface of the urothelium. This allows irritating urinary solutes (such as potassium) to penetrate the underlying lamina propria and muscularis propria, causing tissue irritation.
*   **Mast Cell Activation:** An increased infiltration and degranulation of mast cells within the bladder wall. The release of [[histamine]] and proinflammatory cytokines mediates local tissue damage, pain, and fibrosis.
*   **Neurogenic Inflammation:** Sensitization and upregulation of sensory nerve fibers (C-fibers) in the bladder, leading to an exaggerated pain response to normal physiological bladder filling.
*   **Autoimmune Mechanisms:** Frequently found in association with other autoimmune diseases, though no specific autoantibodies are definitively linked to IC.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Interstitial Cystitis starting from GAG layer breakdown to mast cell activation, sensory nerve sensitization, and subsequent chronic inflammation

### Clinical Features
Patients typically present with a prolonged history of symptoms without evidence of a bacterial infection. 
*   **Suprapubic pain:** Characteristically, the pain exacerbates as the bladder fills and is temporarily relieved upon voiding.
*   **Urinary frequency and urgency:** Patients may feel the need to void dozens of times a day, severely impacting their quality of life.
*   **Sterile Pyuria:** Urinalysis may show mild white blood cells, but urine cultures are consistently negative, distinguishing it from standard bacterial [[cystitis]].

### Gross Pathology & Endoscopy
Diagnosis is often supported by characteristic findings during cystoscopy (often performed with hydrodistention):
*   **Glomerulations:** Pinpoint petechial hemorrhages that appear throughout the bladder mucosa after the bladder is distended with fluid.
*   **Hunner's ulcers (or Hunner's lesions):** Found in only a minority of patients (classic IC). These are localized, red, bleeding areas on the bladder mucosa that represent focal epithelial denudation and ulceration.
*   Reduced bladder capacity due to chronic scarring and loss of compliance.

### Microscopic Pathology (Histopathology)
Biopsies are generally taken to rule out carcinoma in situ but may show the following features in IC:
*   **Urothelium:** Ranging from normal to denuded, thinned, or focally ulcerated.
*   **Lamina Propria:** Shows marked edema, vascular congestion, and hemorrhage.
*   **Inflammatory Infiltrate:** A mixed chronic inflammatory infiltrate composed primarily of [[lymphocytes]], [[macrophages]], and plasma cells. 
*   **Mast Cells:** A hallmark finding in many cases is an increased concentration of mast cells in the mucosal and muscular layers. These can be highlighted using a Toluidine blue stain.
*   **[[Fibrosis]]:** In late stages, the bladder wall becomes thickened and fibrotic, leading to a shrunken, inelastic bladder cavity (a feature shared with the end-stages of repeated chronic cystitis).

### Differential Diagnosis
It is crucial to differentiate Interstitial cystitis from other forms of bladder inflammation:
*   **Acute Cystitis:** Usually caused by bacterial infection (e.g., *E. coli*). Presents with dysuria, urgency, and cloudy urine with >10 WBCs/hpf and positive leukocyte esterase/nitrites on dipstick. Grossly, the bladder mucosa is red, swollen, and hemorrhagic, while microscopically there is an intense neutrophilic exudate.
*   **Chronic Cystitis:** Develops from repeated attacks of acute cystitis. The mucosal epithelium is thickened, red, and granular with polypoid masses, and histology shows patchy ulceration with granulation tissue and chronic inflammatory cells.
*   **Cystitis Follicularis:** A specific morphological variant of chronic cystitis characterized by the prominent formation of lymphoid follicles within the bladder mucosa.

### Mnemonic
To remember the key clinical features of Interstitial Cystitis, use the mnemonic **PAIN**:
*   **P**elvic pain (classically worsens with bladder filling and improves with voiding)
*   **A**bsence of infection (sterile urine cultures)
*   **I**ncreased frequency & urgency
*   **N**egative findings (routine labs and imaging are typically normal; a diagnosis of exclusion)

### Summary Table

#### Distinguishing Features: Interstitial Cystitis vs. Acute Bacterial Cystitis
| Feature | Interstitial Cystitis | Acute Cystitis |
| :--- | :--- | :--- |
| **Primary Etiology** | Unknown / Non-infectious | Bacterial Pathogens |
| **Urine Culture** | Negative (Sterile) | Positive |
| **Pain Characteristic** | Relieved by voiding, worsens on filling | Burning on urination (dysuria) |
| **Endoscopic Findings** | Glomerulations, Hunner's ulcers | Red, swollen, hemorrhagic mucosa |
| **Key Inflammatory Cells** | Mast cells, lymphocytes | [[Leukocyte Classification#Neutrophils\|Neutrophils]] |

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
