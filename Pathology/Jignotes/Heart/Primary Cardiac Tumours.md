---
status: pending
tags: []
subject: Pathology
topic: Heart
up: 434
---

# Primary Cardiac Tumours

Primary cardiac tumours are exceptionally rare, being found in only about 0.04% of autopsies. In contrast, secondary tumours (metastatic deposits from primary sites like lung, breast, or melanoma) are far more common, involving the heart in about 10% of patients with disseminated cancer. 

### Classification of Primary Cardiac Tumours
Primary neoplasms of the heart can be classified according to their biologic behavior and tissue of origin:

| Tumour Behavior | Tumour Types |
| :--- | :--- |
| **Benign Tumours** | Myxoma, Rhabdomyoma, [[Lipoma]], [[Primary Cardiac Tumours#Papillary Fibroelastoma\|Papillary fibroelastoma]], Haemangioma, [[Lymphangioma]] |
| **Malignant Tumours** | [[Angiosarcoma]], [[Rhabdomyosarcoma]], [[Malignant mesothelioma]] |

---

### Cardiac Myxoma

Myxoma is the most common primary cardiac tumour in adults. It is a benign mesenchymal tumour arising from primitive multipotent mesenchymal cells. 

**Etiopathogenesis and Genetics**
*   Most cases are sporadic.
*   Familial syndromes associated with myxomas include:
    *   **McCune-Albright syndrome**: Associated with activating mutations in the *GNAS1* gene (encoding a G protein subunit).
    *   **Carney complex**: Associated with null mutations in the *PRKAR1A* gene.

**Anatomic Location**
*   Approximately 90% of myxomas arise in the atria, with a strong left-to-right preference (LA:RA ratio of approximately 4:1). 
*   The most favored site of origin is the region of the fossa ovalis in the atrial septum.

**Morphologic Features**
*   **Gross Appearance**: Usually single, measuring from <1 cm to >10 cm in diameter. They can be sessile or pedunculated. The appearance varies from globular, hard masses mottled with haemorrhage to soft, translucent, papillary, or villous lesions with a gelatinous appearance.
*   **Microscopic Appearance**: Composed of stellate or globular myxoma cells embedded within an abundant acid mucopolysaccharide ground substance. Characteristically, there are peculiar vessel-like or gland-like structures, along with foci of haemorrhage and [[mononuclear inflammation]]. 

**Clinical Features & Complications**
*   Due to their pedunculated nature, left atrial myxomas can act like a wrecking ball during systole. They move into the atrioventricular valve orifice, causing intermittent, position-dependent obstruction (often referred to as a "ball-valve obstruction"), which can lead to sudden [[syncope]].

> [!warning] Diagram Alert
> gross and microscopic appearance of an atrial myxoma illustrating the pedunculated gelatinous mass attached to the fossa ovalis and the histologic finding of stellate cells in a myxoid stroma

---

### Cardiac Rhabdomyoma

Rhabdomyoma is the most common primary cardiac tumour in children. Due to their frequent spontaneous regression, they are often considered to be a benign hamartoma of [[cardiac muscle]] rather than a true neoplasm.

**Associations**
*   Strongly associated with **[[tuberous sclerosis]]**.

**Morphologic Features**
*   **Gross Appearance**: Present as gray-white myocardial masses up to several centimeters in diameter. They are usually multiple and preferentially involve the ventricles, frequently protruding into the cardiac lumen.
*   **Microscopic Appearance**: Composed of bizarre, markedly enlarged myocytes containing massive collections of [[glycogen]]. 
*   **Characteristic Cells**: Routine histologic processing removes the intracellular glycogen, shrinking the abundant cytoplasm into thin radial strands that stretch from the centrally located nucleus to the cell membrane. This artifact creates the classic **spider cells**.
*   **Immunohistochemistry**: Tumour cells are positive for Desmin, Myogenin, and Myo-D1.

> [!warning] Diagram Alert
> microscopic view of cardiac rhabdomyoma demonstrating the classic spider cells with central nuclei and radiating thin cytoplasmic strands

---

### Papillary Fibroelastoma

**Clinical Profile**
*   These are benign, incidentally identified, small lesions, mostly affecting adults. 
*   **Location**: Found predominantly (>80% of cases) on the cardiac valves. They typically occur on the ventricular surfaces of the semilunar valves and the atrial surfaces of the atrioventricular valves.

**Morphologic Features**
*   **Gross Appearance**: Small lesions, typically 1 to 2 cm in diameter, consisting of a distinctive cluster of hairlike projections.
*   **Microscopic Appearance**: The hairlike projections are covered by surface [[Mechanisms maintining Fluidity of Blood|endothelium]] surrounding a core of myxoid connective tissue rich in mucopolysaccharide matrix and elastic fibers.

> **Mnemonic to remember Primary Cardiac Tumours:**
> **A**dults usually get **A**trial **M**yxomas (Most common in adults).
> **C**hildren usually get **C**ardiac **R**habdomyomas (Most common in children).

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
