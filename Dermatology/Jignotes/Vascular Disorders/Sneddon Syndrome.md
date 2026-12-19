---
status: pending
tags: []
subject: Dermatology
topic: Vascular Disorders
up: 163
---

# Sneddon Syndrome

**Overview and Demographics**
Sneddon syndrome is a significant vascular and neurocutaneous disorder defined by the hallmark combination of fixed livedo (specifically livedo racemosa) and subsequent cerebrovascular infarcts. The condition predominantly affects young to middle-age women.

**Clinical Features**
*   *Cutaneous Findings*: Patients present with livedo racemosa, which manifests as a fixed, vascular erythematous pattern on the skin.
*   *Neurological Findings*: The progressive development of cerebrovascular infarcts (strokes) is a primary defining feature of the condition.
*   *Initial Symptoms*: Headache is often the earliest presenting symptom. Due to this presentation, the condition is frequently misdiagnosed initially as a simple [[migraine]].

**Pathophysiology and Immunologic Associations**
*   **Antibody Association**: A vast majority of cases have autoimmune underpinnings, with up to 85% of patients possessing antiphospholipid antibodies. 
*   **Disease Overlap**: The syndrome frequently overlaps with connective tissue diseases, most notably [[systemic lupus erythematosus]]. Because of the high prevalence of antiphospholipid antibodies, many affected patients would be accurately diagnosed as having [[antiphospholipid antibody syndrome]].
*   **Atypical Subset**: Not all patients with Sneddon syndrome can be formally diagnosed with antiphospholipid antibody syndrome. For this seronegative or atypical subset of patients, the optimal evaluation and therapeutic management remain unclear.

> [!warning] Diagram Alert
> flowchart demonstrating the diagnostic approach to livedo racemosa including evaluation for Sneddon syndrome and antiphospholipid antibody syndrome

**Diagnosis and Clinical Evaluation**

| Feature Category | Characteristics in Sneddon Syndrome |
| :--- | :--- |
| **Cutaneous** | Fixed livedo racemosa |
| **Neurologic** | Headache and cerebrovascular infarcts |
| **Laboratory** | Elevated antiphospholipid antibodies (in ~85% of cases) |
| **Common Misdiagnoses** | Often initially misinterpreted as a migraine |

**Related Conditions and Differential Diagnosis**
*   **Systemic lupus erythematosus**: Patients who have systemic lupus erythematosus along with livedo are highly likely to exhibit more severe disease manifestations, such as renal disease, [[vasculitis]], and the presence of antiphospholipid antibodies, even if they do not present with full-blown Sneddon syndrome.
*   **Divry-van Bogaert syndrome**: This is a distinct but related condition characterized by livedo racemosa, [[seizures]], and significant CNS disease. It is thought to be pathophysiologically related to Sneddon syndrome or moyamoya disease.

**Prognosis and Management**
*   The overall prognosis for patients suffering from Sneddon syndrome is notoriously poor.
*   Therapeutic management is particularly challenging and lacks consensus for patients who do not meet the full criteria for antiphospholipid antibody syndrome.

***

**Mnemonic for Sneddon Syndrome**
*Remember the acronym* **SNEDDON** *to recall the core features of the condition:*

*   **S** - **S**trokes (cerebrovascular infarcts).
*   **N** - **N**ot a simple migraine (headache is a key early presenting symptom).
*   **E** - **E**rythematous fixed skin pattern known as livedo racemosa.
*   **D** - **D**etect antiphospholipid antibodies (present in up to 85% of patients).
*   **D** - **D**emographic typically affected are young to middle-age women.
*   **O** - **O**verlaps significantly with systemic lupus erythematosus and antiphospholipid antibody syndrome.
*   **N** - **N**egative outlook, as the overall prognosis is poor.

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
