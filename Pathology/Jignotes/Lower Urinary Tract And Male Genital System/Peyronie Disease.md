---
status: pending
tags: []
subject: Pathology
topic: Lower Urinary Tract And Male Genital System
up: 752
---

# Peyronie Disease

*Please note that the detailed information provided below regarding Peyronie disease is drawn from external medical knowledge, as the provided sources only list the condition in an index without providing its pathological details. You may want to independently verify this information.*

### Definition
Peyronie disease (also known as penile fibromatosis) is an acquired, localized connective tissue disorder characterized by the formation of dense, fibrous plaques within the tunica albuginea of the penis. This inelastic scar tissue leads to abnormal penile curvature, pain, and potential [[erectile dysfunction]]. 

### Etiopathogenesis
The exact cause is not definitively established, but it is widely considered to be a disorder of abnormal wound healing.
*   **Microtrauma:** The most accepted theory involves repetitive microvascular injury or trauma to the penis (often during sexual intercourse).
*   **Inflammatory Cascade:** Trauma leads to localized bleeding and the trapping of [[Coagulation Cascade)|fibrin]] within the tunica albuginea.
*   **Abnormal Wound Healing:** This triggers an exaggerated [[Termination of Acute Inflammatory Response\|inflammatory response]] characterized by the activation of [[Scleroderma|fibroblasts]] and overexpression of profibrotic cytokines (such as transforming growth factor-beta or [[Cytokines|TGF-β]]).
*   **Fibrosis:** There is an excessive deposition of disorganized [[Alveolar-Capillary Membrane|collagen]] (predominantly Type I collagen and Type III collagen), leading to a rigid fibrous plaque that restricts normal tissue expansion during an [[erection]].

> [!warning] Diagram Alert
> anatomy of the penis highlighting the tunica albuginea and the formation of a fibrous plaque causing penile curvature during an erection

### Clinical Features
Patients usually present with a combination of the following signs and symptoms:

| Clinical Feature | Description |
| :--- | :--- |
| **Penile Curvature** | The most common presenting complaint; the penis bends towards the side of the fibrous plaque during an erection. |
| **Palpable Nodule** | A firm, distinct, painless or tender fibrous plaque can typically be palpated on the dorsal aspect of the penis. |
| **Pain** | Often present during the early inflammatory phase, particularly during an erection. |
| **Erectile Dysfunction** | Difficulty achieving or maintaining an erection, sometimes due to structural deformity, pain, or associated vascular compromise. |

### Morphological Features
As a pathologist evaluating an excised fibrous plaque from a patient with Peyronie disease, the following features are observed:
*   **Gross Pathology:** The lesion appears as a well-demarcated, firm, flat, grayish-white nodule or plaque within the normally elastic tunica albuginea.
*   **Microscopic Pathology:** 
    *   The normal elastic fibers of the tunica albuginea are replaced by dense, hyalinized fibrous tissue.
    *   There is a proliferation of plump fibroblasts and myofibroblasts early in the disease, which later becomes relatively acellular dense collagen.
    *   A mild perivascular chronic inflammatory infiltrate (composed of [[lymphocytes]] and plasmacytes) may be seen in the active phase.
    *   In long-standing, chronic lesions, areas of dystrophic calcification and even heterotopic ossification (bone formation) may develop within the plaque.

### Associations
Peyronie disease belongs to the broader category of superficial fibromatoses and is frequently associated with other related fibroproliferative disorders:
1.  **Dupuytren contracture** (palmar fibromatosis)
2.  **Ledderhose disease** (plantar fibromatosis)
3.  **[[Tympanosclerosis]]** 

### Mnemonic
To easily remember the key features of the condition for exams, use the mnemonic **PEYRONIE**:
*   **P** - **P**laque (fibrous) in the tunica albuginea
*   **E** - **E**rection causes curvature and pain
*   **Y** - **Y**-chromosome (affects males usually middle-aged)
*   **R** - **R**epeated microtrauma (suspected cause)
*   **O** - **O**ssification/calcification in chronic stages
*   **N** - **N**odules are palpable dorsally
*   **I** - **I**nflammation leads to abnormal wound healing
*   **E** - **E**lastic tissue replaced by collagen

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
