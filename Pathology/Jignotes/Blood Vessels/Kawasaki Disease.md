---
status: pending
tags: []
subject: Pathology
topic: Blood Vessels
up: 371
---

# Kawasaki Disease

### Definition and Overview
Kawasaki disease, historically known by the more descriptive term mucocutaneous lymph node syndrome, is a self-limiting acute and subacute febrile illness that predominantly affects infants and young children, with the vast majority of patients being under 4 to 5 years of age. Originally reported in Japan, it is now recognized as the foremost cause of acquired heart disease in children. Pathologically, it is a systemic [[vasculitis]] that involves the inflammation of blood vessels ranging from medium-sized to small arteries, as well as capillaries and veins. 

### Etiopathogenesis
The definitive etiology of the disease remains unknown. However, the widely accepted pathogenetic model suggests the following:
*   **Triggers:** It is believed that unidentified infectious agents trigger the disease onset in genetically predisposed individuals. Other suspected but unconfirmed etiologies include toxic, genetic, and general immunological factors.
*   **Immunological Mechanism:** The vascular damage is largely immune-mediated. A defect in immune regulation leads to the production of anti-endothelial cell antibodies. These autoantibodies attack the inner lining of blood vessels, driving the characteristic vasculitis.

### Clinical Manifestations
The clinical presentation of Kawasaki disease is striking and forms the basis for its diagnosis. The hallmark features include:
*   **Fever:** An acute, self-limiting febrile course.
*   **Mucocutaneous Symptoms:** Patients typically develop prominent erosions of the oral mucosa and conjunctiva. A bright red strawberry tongue and varying forms of skin rash are classic manifestations.
*   **Ocular Findings:** Bilateral conjunctival redness (injection) without exudate.
*   **Lymphatic Involvement:** Enlargement of the lymph nodes, specifically manifesting as unilateral cervical lymphadenopathy.
*   **Laboratory Findings:** Blood tests frequently show an elevated number of circulating [[platelets]] (thrombocytosis) alongside the presence of non-specific anti-endothelial antibodies.

### Major Complications
The most characteristic and life-threatening complication of Kawasaki disease is its predilection for the heart. 
*   **Coronary Artery Aneurysms:** The necrotizing inflammation weakens the vessel walls, frequently resulting in the formation of multiple aneurysms within the coronary arteries. These can be detected via angiography during life or observed at autopsy. 
*   **Other Vascular Involvements:** While coronary arteries are the most critical target, the vasculitis can also result in aneurysms or damage to the renal, mesenteric, hepatic, and pancreatic arteries.

> [!warning] Diagram Alert
> flowchart illustrating the progression from an unknown infectious trigger to the production of anti-endothelial cell antibodies resulting in systemic vasculitis and coronary artery aneurysms in children

### Microscopic Pathology & Vessel Involvement
A biopsy or autopsy specimen of affected vessels demonstrates inflammation of the vessel wall. The distribution of the inflammatory cells and the specific caliber of vessels involved distinguish it from other forms of vasculitis. 

**Table: Profile of Vessel and Cellular Involvement in Kawasaki Disease**

| Anatomical Target / Cell Type | Presence in Kawasaki Disease |
| :--- | :--- |
| **Medium-sized arteries** | Present |
| **Small-sized arteries** | Present |
| **Capillaries** | Present |
| **Veins** | Present |
| **Aorta (Large arteries)** | Absent |
| **Lymphocytes** | Variable / ± |
| **Macrophages** | Variable / ± |
| **Neutrophils** | Variable / ± |
| **Eosinophils** | Variable / ± |

### Easy-to-Remember Mnemonic
To quickly recall the primary clinical signs and features of the disease for exams, use the **KAWASAKI** mnemonic:

*   **K** - **K**ids (Predominantly affects children < 5 years of age)
*   **A** - **A**nti-endothelial cell antibodies
*   **W** - **W**all of vessels inflamed (Vasculitis)
*   **A** - **A**denopathy (Unilateral cervical lymphadenopathy)
*   **S** - **S**trawberry tongue and **S**kin rash
*   **A** - **A**cute febrile illness
*   **K** - **K**onjunctival redness / **K**oronary artery aneurysms
*   **I** - **I**ncreased platelets (Thrombocytosis)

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
