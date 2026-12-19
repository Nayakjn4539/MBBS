---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 348
---

# Abnormal Immunoglobulins

Apart from the five normal classes of [[immunoglobulins]] (IgG, IgA, IgM, IgD, IgE), other structurally similar proteins can be detected in the serum of patients under specific pathological conditions, and occasionally even in healthy individuals. These are collectively termed abnormal immunoglobulins. 

> [!warning] Diagram Alert
> flowchart classifying the different types of abnormal immunoglobulins and their associated neoplastic or pathological conditions

#### 1. Bence Jones Proteins and Multiple Myeloma
These are produced during a neoplastic condition of plasma cells known as [[multiple myeloma]].
* **Pathology:** The cancerous plasma cells synthesize an excessive amount of light chains, leading to a condition classically referred to as light chain disease.
* **Accumulation and Excretion:** These excess light chains are known as Bence Jones proteins. They accumulate in the patient's serum and are subsequently excreted in the urine.
* **Unique Thermal Property:** 
  * Bence Jones proteins possess a unique physical property: they coagulate (precipitate) when heated to **50°C**.
  * They completely redissolve when the temperature is further raised to **70°C**.

> [!warning] Diagram Alert
> test tube sequence demonstrating the unique thermal coagulation at 50 degrees celsius and redissolving property at 70 degrees celsius of bence jones proteins

#### 2. Waldenström's Macroglobulinemia
This condition is a type of B cell lymphoma characterized by the overproduction of a specific large immunoglobulin.
* **Key Antibody:** It is characterized by the excess production of **[[IgM]]** (a macroglobulin).
* **Genetics:** Somatic mutations in the **MYD88 gene** are observed in over 90% of patients with this disorder.
* **Clinical Overlap:** It is closely related to and sometimes seen in the context of multiple myeloma.

#### 3. Heavy Chain Diseases
Heavy chain disease is characterized by the excessive production of heavy chains that are structurally abnormal (short and truncated). They are classified into four recognized types based on the specific heavy chain involved:
1. **$\alpha$ chain disease**: Also known as **Seligmann's disease**.
2. **$\gamma$ chain disease**: Also known as **Franklin's disease**.
3. **$\mu$ chain disease**
4. **$\delta$ chain disease**

*Mnemonic to remember the eponyms:* 
* **F**ranklin goes with **G**amma (**F-G**)
* **S**eligmann goes with **A**lpha (**S-A**)

#### 4. Cryoglobulinemia
Listed alongside multiple myeloma and heavy chain disease, [[cryoglobulinemia]] is another pathological condition where structurally similar abnormal immunoglobulins (cryoglobulins) are found in the serum. 

#### Summary of Abnormal Immunoglobulins

| Condition / Disease | Hallmark Protein | Key Characteristics |
| :--- | :--- | :--- |
| **Multiple myeloma** | Bence Jones proteins (Light chains) | Coagulates at 50°C, redissolves at 70°C; excreted in urine. |
| **Waldenström's macroglobulinemia** | Excess IgM | B cell lymphoma; strongly associated with MYD88 gene mutation. |
| **Seligmann's disease** | Truncated $\alpha$ heavy chains | A specific type of heavy chain disease. |
| **Franklin's disease** | Truncated $\gamma$ heavy chains | A specific type of heavy chain disease. |
| **Cryoglobulinemia** | Cryoglobulins | Pathological condition involving abnormal proteins in the serum. |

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
