---
status: pending
tags: []
subject: Pathology
topic: Skin
up: 937
---
# Erythema Nodosum

### Overview and Definition
Erythema nodosum is an inflammatory condition that represents a form of panniculitis (inflammation of the subcutaneous fat). The condition frequently manifests as a postinfectious syndrome linked to specific bacterial infections. 

### Etiology and Associations
The development of erythema nodosum is classically associated with a hypersensitivity response to various systemic stimuli. 
*   **Bacterial Infections:** It is prominently triggered by Streptococci species, presenting as a post-infectious complication alongside other well-documented streptococcal sequelae such as [[rheumatic fever]] and poststreptococcal glomerulonephritis.
*   **Leprosy:** A severe variant known as [[Leprosy|erythema nodosum leprosum]] occurs in patients infected with *Mycobacterium leprae*.
*   *Additional Etiologies:* Other established triggers include [[sarcoidosis]], [[inflammatory bowel disease]] (IBD), [[tuberculosis]], and certain medications like [[oral contraceptive pills]].

> [!warning] Diagram Alert
> visual representation of the lower extremities showing the typical distribution of erythema nodosum lesions on the anterior shins

### Erythema Nodosum Leprosum (ENL)
Erythema nodosum leprosum (ENL), also termed a **Type II lepra reaction**, is a specific, severe clinicopathological variant seen in leprosy patients.
*   **Pathogenesis:** ENL is a **Type III hypersensitivity reaction** (immune complex-mediated hypersensitivity) directed against mycobacterial antigens.
*   **Clinical Context:** It is usually encountered in the lepromatous leprosy and borderline lepromatous leprosy subtypes.
*   **Mechanism:** These specific leprosy subtypes are characterized by an antigen excess, which facilitates the formation and deposition of immune complexes in the tissues, subsequently triggering the inflammatory reaction.

### Pathogenesis and Histopathology 
Refer [[Dermatology/Jignotes/Panniculitis/Erythema Nodosum|Erythema Nodosum]] for a more clinical review. 
*   **Inflammatory Pattern:** Primarily a septal panniculitis, meaning the inflammation is largely confined to the connective tissue septa separating the fat lobules, rather than the fat lobules themselves.
*   **Vascular Involvement:** Typically, there is an absence of true [[vasculitis]] in classic erythema nodosum.
*   **Cellular Infiltrate:**
    *   *Early lesions:* Predominantly [[Leukocyte Classification#Neutrophils|neutrophils]] and edema within the septa.
    *   *Late lesions:* Shift to a mononuclear infiltrate composed of [[lymphocytes]], histiocytes, and multinucleated giant cells.
    *   **Miescher radial granulomas:** Small, highly characteristic nodular aggregates of histiocytes arranged around a central cleft.

### Clinical Features 
*Please note that the clinical presentation details below are not from my sources and you may want to independently verify them.*
*   **Presentation:** Sudden onset of poorly demarcated, exquisitely tender, erythematous nodules.
*   **Location:** Most commonly located on the anterior aspect of the lower legs (shins).
*   **Progression:** Lesions flatten and evolve to resemble bruises (erythema contusiformis) over several weeks. They heal without ulceration or scarring.
*   **Systemic Symptoms:** Frequently accompanied by fever, malaise, and arthralgias.

### Mnemonic for Causes
To easily remember the common triggers for erythema nodosum, use the mnemonic **NODOSUM** *(Note: mostly derived from external medical knowledge for memory aid)*:
*   **N** - No known cause (idiopathic)
*   **O** - [[Oral contraceptives]] (and pregnancy)
*   **D** - Drugs (sulfonamides, iodides)
*   **O** - Other infections (fungal infections, tuberculosis)
*   **S** - Streptococci
*   **U** - [[Ulcerative colitis]] / [[Crohn's disease]]
*   **M** - [[Mycobacterium leprae]] (causing ENL) / Malignancy

### Comparative Table

| Feature | Classic Erythema Nodosum | Erythema Nodosum Leprosum |
| :--- | :--- | :--- |
| **Primary Trigger** | Post-infectious (Streptococci), Drugs, Autoimmune | Mycobacterial antigens |
| **Hypersensitivity Type** | Type IV (Delayed) *(Requires independent verification)* | Type III (immune complex-mediated hypersensitivity) |
| **Associated Disease Subtype** | Various systemic conditions | Lepromatous leprosy and borderline lepromatous leprosy |
| **Pathogenic State** | Hyper-reactive immune state | Antigen excess |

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
