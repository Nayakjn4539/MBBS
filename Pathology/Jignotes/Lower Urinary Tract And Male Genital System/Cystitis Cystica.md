---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 743
---

# Cystitis Cystica

*(Note: The detailed pathogenetic, macroscopic, and microscopic features provided below include information from outside of the given sources and you may want to independently verify that information. The association with bladder adenocarcinoma is directly supported by the provided texts).*

### Definition and Overview
Cystitis cystica is a benign, reactive condition of the [[urinary bladder]] characterized by the formation of submucosal fluid-filled cysts. It represents a hyperplastic and metaplastic response of the normal urothelium (transitional epithelium) to persistent mucosal injury. 

> [!warning] Diagram Alert
> Flowchart detailing the progression from chronic bladder irritation to the downward proliferation of urothelium forming von Brunn nests, and their subsequent cystic degeneration into Cystitis Cystica

### Etiology and Pathogenesis
The condition develops through a distinct sequence of reactive epithelial changes:
1. **Chronic Irritation:** Ongoing mucosal damage caused by a chronic urinary tract infection, [[urolithiasis]] (bladder stones), or prolonged use of a Foley catheter triggers epithelial hyperplasia.
2. **Epithelial Proliferation:** The irritated urothelium proliferates downward into the underlying lamina propria, forming solid, spherical clusters of cells known as von Brunn nests.
3. **Cystic Degeneration:** The central urothelial cells within these von Brunn nests undergo degeneration or begin actively secreting fluid. This transforms the solid nests into cystic spaces, establishing the defining lesion of cystitis cystica.

### Morphological Features

#### Gross Pathology
*   During a cystoscopy, it appears as small, translucent, dome-shaped **mucosal vesicles** or cysts projecting from the bladder wall.
*   The cysts are most frequently localized to the bladder trigone and bladder neck.
*   The surrounding bladder mucosa is often hyperemic and edematous secondary to chronic inflammation.

#### Microscopic Pathology
| Feature | Histological Description |
| :--- | :--- |
| **Epithelium** | Presence of urothelial nests dipping deep into the lamina propria. |
| **Cyst Formation** | Distinct central cystic dilatation within the epithelial nests. |
| **Cyst Lining** | The cystic spaces are typically lined by a layer of flattened or cuboidal [[Simple diffusion\|epithelial cells]]. |
| **Stroma** | The intervening connective tissue exhibits signs of chronic inflammation, predominantly consisting of [[lymphocytes]] and plasma cells. |

*Clinical Pearl: When the cells lining these cystic spaces undergo further metaplasia into a mucin-secreting, intestinal-type columnar epithelium, the condition is termed [[cystitis glandularis]]. The two entities frequently coexist.*

### Clinical Features and Complications
Patients are usually asymptomatic from the cysts themselves but often present with symptoms related to the underlying [[chronic cystitis]], such as urinary frequency, urgency, dysuria, or microscopic [[hematuria]]. 

The most critical aspect of cystitis cystica is its potential relationship with bladder malignancy:
*   **Malignant Potential:** Cystitis cystica is known to arise in association with or serve as a precursor to [[adenocarcinoma]] of the urinary bladder. 
*   **Tumor Characteristics:** Primary adenocarcinoma of the bladder is a rare malignancy that typically demonstrates a distinct glandular and tubular pattern, which may present with or without mucus production. 
*   **Other Origins:** Besides cystitis cystica, this rare adenocarcinoma can also arise from exstrophy of the bladder (accompanied by glandular metaplasia), urachal rests, and periurethral or periprostatic glands.

### Mnemonic
To easily remember the pathogenesis and clinical significance of this condition, remember the **"3 C's of Cystitis Cystica"**:
*   **C**hronic irritation (the underlying trigger)
*   **C**ysts in the lamina propria (the morphological hallmark)
*   **C**arcinoma risk (associated with rare Adenocarcinoma)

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
