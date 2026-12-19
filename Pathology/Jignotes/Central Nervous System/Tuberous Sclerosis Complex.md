---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1077
---


# Tuberous Sclerosis Complex (TSC)

[[Tuberous sclerosis]] is a multisystem disease characterized by a combination of skin lesions, CNS involvement, and renal involvement. 

> [!warning] Diagram Alert
> flowchart showing the multisystem hamartomatous lesions of Tuberous Sclerosis Complex including CNS, cardiac, and renal manifestations

### Renal Manifestations
*   Patients with tuberous sclerosis frequently develop bilateral angiomyolipomas.
*   An [[angiomyolipoma]] is a hamartoma of the [[kidney]].
*   **Composition:** These lesions contain differentiated tissue elements derived from [[blood vessels]], smooth muscle, and fat.

### Cardiac Manifestations
*   The disease is strongly associated with rhabdomyoma, which is the most common primary tumour of the heart in children.
*   **Microscopic Pathology:** Biopsy of the tumour characteristically shows spider cells.
*   **Immunohistochemistry:** The tumour cells are positive for skeletal muscle markers including desmin, myogenin, and myo D.

### Central Nervous System (CNS) Manifestations
*(Note: The provided sources state that the disease features CNS involvement, but they do not detail the specific neurological pathology. The following specific CNS information is provided from outside medical knowledge to enhance understanding and should be independently verified.)*

*   **Cortical Tubers:** Hamartomas in the cerebral cortex that disrupt normal neural architecture and are a primary cause of [[seizures]] and [[Somatotropes|intellectual disability]].
*   **Subependymal Nodules (SENs):** Asymptomatic nodular growths lining the walls of the ventricular system.
*   **Subependymal Giant Cell Astrocytomas (SEGAs):** Low-grade glioneuronal tumours that often grow near the foramen of Monro. If they enlarge, they can block cerebrospinal fluid flow and cause obstructive [[hydrocephalus]].

### Summary of Tumour Associations in Tuberous Sclerosis

| Organ System | Tumour/Lesion Type | Key Pathological Features |
| :--- | :--- | :--- |
| **Kidney** | Angiomyolipoma | Hamartoma composed of blood vessels, smooth muscle, and fat; frequently bilateral. |
| **Heart** | Rhabdomyoma | Most common pediatric cardiac tumour; shows spider cells; IHC positive for desmin, myogenin, and myo D. |
| **Brain** *(Outside Info)* | Cortical tubers, SEGA | Hamartomatous growths causing seizures and potential ventricular obstruction. |

### Mnemonic
To easily remember the core triad of Tuberous Sclerosis, use the letters **TSC**:
*   **T** – **Tumours** (e.g., Rhabdomyoma in the heart, Angiomyolipoma in the kidney)
*   **S** – **Skin** lesions 
*   **C** – **CNS** involvement (e.g., Cortical tubers, seizures)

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
