---
status: pending
tags: []
subject: Psychiatry
topic: Emergency And Somatic Psychiatry
up: 230
---

# Subcaudate Tractotomy

**Stereotactic Subcaudate Tractotomy** is a highly specialized and rare somatic psychiatric treatment that falls under the umbrella of **psychosurgery**. While historical psychosurgery (like the prefrontal lobotomy) was crude and carried immense side effects, modern subcaudate tractotomy is performed using precise stereotactic methods to minimize collateral brain tissue damage. 

This procedure is strictly considered a *treatment of last resort* and is almost never encountered in routine psychiatric practice. It is reserved solely for patients with severe, chronic, and profoundly incapacitating mental illnesses that have failed to respond to all other available treatments, including extensive pharmacotherapy, psychotherapy, and Electroconvulsive Therapy (ECT).

### Anatomical Basis and Procedure
*   **Technique:** The procedure uses stereotactic targeting to safely navigate to the exact neural target. Lesions are typically produced via electrocoagulation, freezing, or Yttrium-90 seeds.
*   **The Target:** A large surgical lesion is strategically produced in the **subcaudate region**. 
*   **The Goal:** The procedure aims to sever or disrupt hyperactive white matter tracts connecting the frontal lobes to the limbic system (often associated with the Papez circuit), effectively short-circuiting the neural loops responsible for overwhelming emotional distress and tension.
*   *Related Procedure:* If a small subcaudate lesion is combined with a lesion in the cingulate bundle, the surgery is instead termed a **Stereotactic Limbic Leucotomy**. 

### Clinical Indications
Because this intervention involves irreversible destruction of brain tissue, the threshold for its use is incredibly high. 

**Mnemonic:** To remember the key indications for a Subcaudate Tractotomy, just think of a **SODA**! 
*When every pill and therapy fails to refresh the patient's mind, you might need a surgical* **SODA**:
*   **S** - **S**chizo-affective disorder (specifically for severe and intractable cases)
*   **O** - **O**bsessive-Compulsive Disorder (chronic, severe, and incapacitating forms)
*   **D** - **D**epression (chronic, severe, incapacitating major depressive episodes with high suicide risk)
*   **A** - **A**nxiety (severe, intractable, and paralyzing anxiety disorders)

### Pre-Treatment Ethics and Prognosis
*   **Informed Consent:** This is an absolute necessity. Consent must be obtained comprehensively by both the treating psychiatric team and the neurosurgeon. If the patient lacks capacity, complex legal and local proxy consent procedures must be followed.
*   **Prognostic Indicators:** Patients who have an intact and well-maintained **premorbid personality** tend to show the best prognostic outcomes.
*   **Symptomatic Relief:** The maximum therapeutic benefit is typically observed in the reduction of profound subjective distress, agitation, and tension, rather than the complete erasure of all psychiatric symptoms. 

### Side Effects and Complications

| Category | Details |
| :--- | :--- |
| **Neurological Risks** | <br> • **Seizures:** There is a less than 1% risk of developing post-operative seizures.<br> • **Mortality:** The risk of mortality is exceptionally low for a neurosurgical procedure, estimated at 1:1,000 to 1:10,000. |
| **Psychological Risks** | <br> • **Personality Changes:** Unlike the lobotomies of the past, the risk of severe personality change is very uncommon with modern stereotactic subcaudate tractotomy. |
| **Clinical Reality** | <br> • **Availability:** Extremely rare globally. Most psychiatrists will never refer a patient for this procedure during their entire career. |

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
