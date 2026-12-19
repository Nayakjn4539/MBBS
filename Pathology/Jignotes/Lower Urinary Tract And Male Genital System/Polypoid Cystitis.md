---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 741
---

# Polypoid Cystitis

*(Note: The specific entity "polypoid cystitis" is not described in the provided sources. The following comprehensive medical notes are derived from external expert pathological knowledge, which you may wish to independently verify.)*

### Definition
Polypoid cystitis is a benign, reactive inflammatory lesion of the [[urinary bladder]] characterized by marked submucosal edema that leads to the formation of broad, bulbous mucosal projections. It is a non-neoplastic condition that clinically and cystoscopically mimics urothelial carcinoma.

### Etiology and Pathogenesis
The condition is triggered by chronic mechanical irritation or severe inflammation of the bladder mucosa.
*   **Most Common Cause:** Long-term use of an indwelling urinary catheter (e.g., Foley catheter), which chronically traumatizes the bladder wall.
*   **Other Causes:**
    *   Vesical calculi (bladder stones).
    *   Previous bladder surgery or unabsorbed sutures.
    *   [[Radiation therapy]] to the pelvic region.
    *   Vesical fistulas (e.g., colovesical or vesicovaginal fistulas).

**Mnemonic** for the causes of Polypoid Cystitis: **CRISP**
*   **C**atheters (indwelling)
*   **R**adiation
*   **I**nflammation/Infection (chronic)
*   **S**tones (vesical calculi)
*   **P**rocedures (past surgery/fistulas)

### Clinical Features
Patients often present with nonspecific lower urinary tract symptoms or signs related to the underlying irritation:
*   Gross hematuria or microscopic hematuria.
*   Dysuria (painful urination).
*   Increased urinary frequency and urgency.
*   Incidental discovery as a mass during cystoscopy or pelvic imaging, causing high clinical suspicion for malignancy.

### Morphology

#### Gross Appearance
*   Presents as exophytic, broad-based, bulbous to polypoid masses protruding into the bladder lumen.
*   The surface is generally smooth but may be ulcerated or erythematous.
*   Typically located at the bladder dome or posterior wall, which correspond to the areas most frequently irritated by the tip of a catheter.

> [!warning] Diagram Alert
> Gross and microscopic comparison of polypoid cystitis showing broad edematous polyps versus papillary urothelial carcinoma showing delicate branching fibrovascular cores

#### Microscopic Features
*   **Stroma:** The core of the polypoid projections consists of markedly edematous lamina propria (submucosa) with widely spaced spindle cells and prominent dilated [[blood vessels]].
*   **Inflammation:** A dense infiltrate of chronic inflammatory cells, including [[lymphocytes]], plasma cells, and [[macrophages]]. Acute inflammation featuring [[Leukocyte Classification#Neutrophils|neutrophils]] may be present, particularly if the surface is ulcerated.
*   **Urothelium:** The overlying urothelium may appear normal, hyperplastic, or show reactive atypia. True malignant cytological features (e.g., severe pleomorphism, atypical mitoses) are absent.
*   *Lack of true papillae:* Unlike neoplasms, these lesions do not have complex, branching, delicate fibrovascular cores.

### Differential Diagnosis
The most critical differential diagnosis for the pathologist and urologist is **papillary urothelial carcinoma**.

| Feature | Polypoid Cystitis | Papillary Urothelial Carcinoma |
| :--- | :--- | :--- |
| **Architecture** | Broad, bulbous, edematous polypoid fronds | Delicate, complex, branching fibrovascular cores |
| **Stroma** | Massive edema, marked inflammation | Scant stroma within the delicate cores |
| **Urothelium** | Normal thickness or reactive hyperplasia | Thickened, disorganized with loss of polarity |
| **Cytology** | Reactive changes only; no true atypia | Neoplastic atypia (enlarged, hyperchromatic nuclei) |
| **Clinical Clue** | History of indwelling catheter | Often spontaneous, usually older patients |

### Treatment and Prognosis
*   Removal of the offending agent (e.g., removing or changing the indwelling catheter).
*   Treatment of any underlying infection.
*   The condition is entirely benign and usually resolves spontaneously once the source of mechanical irritation or inflammation is eliminated.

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
