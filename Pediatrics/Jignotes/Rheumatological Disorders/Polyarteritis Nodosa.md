---
status: pending
tags: []
subject: Pediatrics
topic: Rheumatological Disorders
up: 449
---

# Polyarteritis Nodosa

### Polyarteritis Nodosa (PAN) in Children

**Polyarteritis Nodosa** (PAN) is a rare form of **systemic vasculitis** in childhood. It is characterized by necrotizing inflammation of medium-sized muscular arteries. The clinical manifestations can be extremely variable due to the involvement of multiple organ systems.

#### Clinical Manifestations
Due to multisystem involvement, the presentation of **Polyarteritis Nodosa** can be highly variable. Common features include:
*   **Constitutional Symptoms:** **[[Fever]]**
*   **Cardiovascular:** **[[Cardiovascular Diseases|Hypertension]]** (seen in up to 80% of patients)
*   **Gastrointestinal:** **Abdominal pain**
*   **Musculoskeletal:** **[[Arthritis]]** and **myalgia**
*   **Cutaneous:** Skin involvement is prominent, especially **[[livedo reticularis]]**. Other skin findings may include **skin nodules** and **skin infarcts**.
*   **Neurological:** Central nervous system involvement can present as **[[seizures]]** or **[[Urea Cycle|encephalopathy]]**. Peripheral nervous system involvement typically presents as a **[[Inherited Peripheral Neuropathy\|peripheral neuropathy]]**, specifically **mononeuritis multiplex**. 

*(Note: Children presenting with early-onset PAN, accompanied by vasculopathy, livedo reticularis, and recurrent stroke, should be evaluated for an underlying monogenic condition known as **deficiency of adenosine deaminase type 2** or **DADA2**.)*

#### Pathological and Diagnostic Evaluation
*   **Histopathology**: The definitive pathological diagnosis requires a biopsy demonstrating **fibrinoid necrosis** in small to medium-sized arteries. The inflammation is typically segmental, with a particular predilection for the **bifurcation of vessels**.
*   **Angiography**: Angiographic imaging may reveal characteristic **microaneurysms** or occlusions, especially in the **renal arteries** or the **celiac axis**.

> [!warning] Diagram Alert
> angiogram demonstrating microaneurysms in the renal arteries or celiac axis

#### Classification Criteria for Childhood PAN
According to the established classification criteria, the diagnosis of childhood **Polyarteritis Nodosa** requires:

**Major Criterion:**
*   A **tissue biopsy** demonstrating small and medium-size artery **necrotizing vasculitis**.
*   *OR* **Angiographic abnormalities** (demonstrating **aneurysms** or occlusions).

**Plus at least ONE of the following minor criteria:**
*   **Skin involvement:** e.g., **livedo reticularis**, **subcutaneous nodules**, or **skin infarcts**.
*   **Musculoskeletal:** **Myalgia** or muscle tenderness.
*   **Cardiovascular:** **[[Systemic hypertension]]**.
*   **Renal:** Abnormal **urinalysis** and/or impaired **[[Renal Function Tests|renal function]]**.
*   **Neurological:** **Mononeurropathy** or **polyneuropathy**.

#### Treatment and Management
The management of PAN requires aggressive and sustained **[[immunosuppression]]**.
*   **Induction Therapy:** Initial treatment typically consists of **[[cyclophosphamide]]** combined with **[[prednisolone]]** to rapidly control the severe inflammation.
*   **Maintenance Therapy:** Once remission is achieved, patients are transitioned to long-term maintenance immunosuppression. Options include:
    *   **[[Azathioprine]]**
    *   **[[Methotrexate]]**
    *   **[[Mycophenolate mofetil]]** (**MMF**)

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
