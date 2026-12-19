---
status: pending
tags: []
subject: Dermatology
topic: Genetic Pigmentary Disorders
up: 224
---

# Griscelli Syndrome

**Overview & Pathogenesis**
*   Griscelli syndrome (GS) is a rare genetic disorder characterized by a defect in melanocyte transport.
*   Normal pigment distribution requires the functional myosin-5a/RAB27A/melanophilin tripartite protein complex. 
*   This complex is necessary to successfully capture mature melanosomes within the peripheral actin network for subsequent transfer into adjacent [[keratinocytes]].
*   Mutations in any of the three genes encoding these specific proteins cause a distinct subtype of Griscelli syndrome.

**Genetics & Inheritance**
*   The condition is transmitted via autosomal recessive inheritance.

**General Clinical Features**
*   Patients typically present with mild skin hypopigmentation and hair hypopigmentation.
*   The presence of **silver hair** is a hallmark sign.
*   *Crucial diagnostic clue:* Patients with Griscelli syndrome do **not** have a bleeding tendency. This absence of a bleeding diathesis is the primary way to clinically distinguish it from [[Hermansky-Pudlak syndrome]].

> [!warning] Diagram Alert
> flowchart illustrating the differentiation of silvery hair syndromes based on neurological symptoms immunological defects and bleeding tendencies

**Subtypes of Griscelli Syndrome**
There are three distinct variants of the syndrome, dictated by the exact gene mutation. 

| Subtype | Mutated Gene | Affected Protein | Core Clinical Features |
| :--- | :--- | :--- | :--- |
| **Griscelli syndrome type 1** (GS1) | MYO5A gene | Actin-associated myosin Va motor protein | Presents with silver hair and primary neurologic dysfunction. Patients have *no* immunologic disease. It is widely considered to be identical to Elejalde syndrome. |
| **Griscelli syndrome type 2** (GS2) | RAB27A gene | RAB27A protein | Presents with silver hair, severe recurrent infections, and [[hemophagocytic lymphohistiocytosis]] (HLH), which is typically triggered by viruses. While patients lack primary neural defects, secondary neurologic disease can occur secondary to leukocytes infiltrating the brain. |
| **Griscelli syndrome type 3** (GS3) | MLPH gene | Melanophilin | Disease is restricted *only* to cutaneous hypopigmentation. Patients lack both neurologic and immunologic systemic involvement. |

**Mnemonic for Griscelli Syndrome Subtypes:**
You can easily remember the genes and their dominant features using the **"1-2-3 M-R-M"** rule:
*   **Type 1 = M**YO5A  ➔ **M**ental/Motor issues (Primary neurologic dysfunction).
*   **Type 2 = R**AB27A ➔ **R**aging immune response/Recurrent infections (hemophagocytic lymphohistiocytosis).
*   **Type 3 = M**LPH   ➔ **M**elanin only (Only cutaneous hypopigmentation).

**Differential Diagnosis**
*   **Hermansky-Pudlak syndrome**: Patients present with oculocutaneous albinism but possess a bleeding tendency, which clearly separates it from GS.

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
