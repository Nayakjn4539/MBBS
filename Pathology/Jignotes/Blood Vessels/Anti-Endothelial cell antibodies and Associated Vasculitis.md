---
status: pending
tags: []
subject: Pathology
topic: Blood Vessels
up: 367
---
### Anti-Endothelial Cell Antibodies and Associated Vasculitis

**Overview and Pathogenesis**
Anti-endothelial cell antibodies (AECAs) are a specific group of autoantibodies directed against antigens located on the surface of [[Mechanisms maintining Fluidity of Blood|endothelial cells]]. Their presence is a hallmark of certain immunologically mediated forms of [[vasculitis]] (inflammation of the blood vessel wall).

*   **Mechanism of Injury:** The formation of these antibodies is primarily induced by defects in immune regulation. Once formed, they bind to the vascular endothelium, leading to endothelial activation, endothelial injury, and subsequent localized [[inflammation]]. 
*   **Role in Vasculitis:** Vasculitis most commonly has a non-infectious, immunologic basis. Along with immune complex deposition and antineutrophil cytoplasmic antibodies (ANCAs), anti-endothelial cell antibodies represent one of the three major immunologic mechanisms driving these vascular pathologies.

> [!warning] Diagram Alert
> Schematic showing an anti-endothelial cell antibody binding to the endothelial surface of a blood vessel, leading to complement activation, leukocyte recruitment, and subsequent endothelial injury.

---

### Classification of Immunologic Vasculitis
To understand where anti-endothelial cell antibodies fit into the broader picture of vascular pathology, it is helpful to classify immunologic vasculitis based on its primary mechanism:

| Immunologic Mechanism | Pathogenesis | Classic Disease Examples |
| :--- | :--- | :--- |
| **Immune Complex Mediated** | Deposition of circulating antigen-antibody complexes (Type III hypersensitivity) | [[Polyarteritis nodosa]] (PAN), [[Henoch-Schönlein purpura]], Serum sickness |
| **ANCA Mediated** | Antibodies directed against neutrophil cytoplasmic antigens (MPO or PR3) | [[Wegener granulomatosis]], [[Microscopic polyangiitis]], [[Churg-Strauss syndrome]] |
| **Anti-Endothelial Cell Antibodies** | Antibodies targeting the vascular endothelium | [[Kawasaki disease]], [[Systemic lupus erythematosus]] |

---

### Major Diseases Associated with Anti-Endothelial Cell Antibodies

#### 1. Kawasaki Disease (Mucocutaneous Lymph Node Syndrome)
Kawasaki disease is the most prominent vasculitis associated with the presence of anti-endothelial cell antibodies. It typically presents as an acute, self-limiting illness but carries the risk of severe cardiovascular complications.

*   **Target Vessels:** It is a medium-vessel vasculitis with a striking predilection for the coronary arteries. 
*   **Demographics:** Predominantly affects children under the age of 5 years.
*   **Major Complications:** The resulting arteritis can lead to the formation of a coronary artery aneurysm, which may rupture or thrombose, causing a [[Myocardial Infarction)|myocardial infarction]] even in young children.

**Funny and Easy Mnemonic for Kawasaki Disease:**
To remember the clinical presentation and laboratory findings of Kawasaki disease, remember the mnemonic **KAWASAKI**:
*   **K** - **K**onjunctival redness (Conjunctival injection)
*   **A** - **A**ge < 5 years
*   **W** - **W**all of blood vessels inflamed (Vasculitis)
*   **A** - **A**denopathy (Typically unilateral cervical lymphadenopathy)
*   **S** - **S**trawberry tongue and Skin rash
*   **A** - **A**nti-endothelial cell antibodies (Positive laboratory finding)
*   **K** - **K**oronary artery involvement (Most specific and dangerous feature)
*   **I** - **I**ncreased platelets (Thrombocytosis)

#### 2. Systemic Lupus Erythematosus (SLE)
Systemic lupus erythematosus is a multisystem autoimmune disorder characterized by a wide array of autoantibodies. 
*   **Vascular Involvement:** Patients with SLE often develop a secondary vasculitis. While much of the vascular damage in SLE is caused by immune complex deposition (Type III hypersensitivity), anti-endothelial cell antibodies also play a significant role in directly targeting and damaging the vascular endothelium.
*   **Clinical Consequence:** This contributes to the widespread necrotizing vasculitis seen in various tissues of SLE patients, affecting capillaries, small arteries, and arterioles. 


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
