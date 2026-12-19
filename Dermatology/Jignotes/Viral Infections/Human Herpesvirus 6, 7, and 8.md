---
status: pending
tags: []
subject: Dermatology
topic: Viral Infections
up: 79
---

# Human Herpesvirus 6, 7, and 8

### Human Herpesviruses 6, 7, and 8: An Overview
Human herpesviruses (HHV) are double-stranded DNA viruses that replicate within the host cell nucleus. They are characterized by their ability to establish lifelong latent infections in immunologically protected cells, with intermittent replicative episodes. 

***

### Human Herpesvirus 6 (HHV-6)
Human Herpesvirus 6 is primarily known for causing childhood exanthems but can also lead to severe complications in immunocompromised patients.

#### Clinical Manifestations
*   **Exanthem Subitum (Also known as [[Roseola Infantum]] or Sixth Disease):**
    *   **Target Population:** Primarily seen in young children and infants.
    *   **Symptoms:** Classically presents with a high-grade fever that abruptly resolves, immediately followed by the eruption of a maculopapular rash.
    *   **Pathognomonic Sign:** **Nagayama spots** (also known as uvulopalatoglossal spots), which are erythematous papules located on the soft palate and uvula.
*   **Reactivation in Immunosuppression:**
    *   Can reactivate in immunocompromised hosts (e.g., patients undergoing autologous stem-cell transplantation), leading to potentially fatal systemic infections with skin involvement.
    *   Occasionally associated with the resolution of [[generalized eruptive histiocytoma]] following an episode of exanthem subitum.

> [!warning] Diagram Alert
> Clinical timeline of Roseola Infantum showing the abrupt drop in high fever followed immediately by the onset of a diffuse maculopapular rash on the trunk

***

### Human Herpesvirus 7 (HHV-7)
Human Herpesvirus 7 is most notably associated with the development of [[Pityriasis rosea]], an acute, self-limiting papulosquamous eruption.

#### Clinical Features of Pityriasis Rosea
*   **Initial Presentation:** Begins with a single, large primary lesion known as the **Herald patch** (or mother patch).
*   **Secondary Eruption:** Followed days to weeks later by the eruption of multiple smaller, scaly papules and annular plaques.
*   **Scale Morphology:** Features a characteristic **collarette of scales** (the outer edge of the scale is attached to the margin, while the inner edge is free).
*   **Distribution:** The lesions align along the lines of Langer on the trunk, creating a classic **Christmas tree pattern**. 
*   **Clinical Sign:** Demonstrates the **hanging curtain sign** when the skin is stretched along the long axis of the patch.
*   **Duration:** The condition is self-limiting and generally fades slowly over 4 to 6 weeks.

***

### Human Herpesvirus 8 (HHV-8) 
Human Herpesvirus 8 (also known as Kaposi sarcoma-associated herpesvirus) exhibits a strong tropism for vascular endothelial cells and lymphoid tissues. It is an oncogenic virus associated with three major distinct lymphoproliferative and neoplastic diseases:
1.  **[[Kaposi sarcoma]] (KS)**
2.  **Primary effusion lymphoma (PEL)**
3.  **Multicentric Castleman disease (MCD)**

#### Kaposi Sarcoma (KS)
KS is a multifocal, low-grade vascular tumor formed by the neoplastic proliferation of abnormal vascular endothelial cells. It is strongly linked to immunosuppression, particularly [[Acquired Immunodeficiency Syndrome]] (AIDS).

##### Clinical Variants of Kaposi Sarcoma

| Feature | Classic Kaposi Sarcoma | Epidemic (AIDS) Kaposi Sarcoma |
| :--- | :--- | :--- |
| **Risk Group** | Older individuals (6th or 7th decade) | Young homosexual men, intravenous drug users |
| **Lesion Morphology** | Large bluish-red or dark brown plaques/nodules | Small bluish-red or dark brown papules, plaques, or nodules |
| **Number & Size** | A few, large lesions | Multifocal, widespread, small, oval lesions arranged along lines of body cleavage |
| **Primary Location** | Lower extremities | Trunk, head, and neck |
| **Mucosal Involvement**| May or may not be present | Frequently involves adjacent mucosae |
| **Lymph Node Involvement**| Uncommon (~10% of cases) | Highly frequent (often presents with generalized lymphadenopathy) |
| **Visceral Involvement** | Uncommon | Very frequent (can involve all viscera except the brain) |

##### Histopathology of Kaposi Sarcoma
The histopathologic appearance of KS varies by the stage of the lesion:
*   **Early Macular Lesions:** Demonstrate irregularly shaped, ectatic blood vessels interspersed with a mixed inflammatory infiltrate containing [[lymphocytes]] and plasma cells. Endothelial cells may protrude into the vascular lumen, resembling buds (known as the **promontory sign**).
*   **Plaque/Nodular Lesions:** Characterized by a dense proliferation of **spindle cells** forming slit-like vascular spaces. These spaces are typically filled with extravasated [[Red Cells|erythrocytes]] and hemosiderin deposits (which give the tumors their classic purple/brown clinical hue).

> [!warning] Diagram Alert
> Microscopic slide of Kaposi Sarcoma showing dense fascicles of spindle cells with slit-like vascular spaces containing extravasated red blood cells

##### Treatment and Management of Kaposi Sarcoma
Management is highly dependent on the immune status of the patient and the extent of the disease:
*   **Epidemic (AIDS-associated) KS:** 
    *   The cornerstone of therapy is immune rescue via **[[Ritonavir|highly active antiretroviral therapy]] (HAART)**. Effective HAART leads to the involution of KS lesions in about 50% of patients after approximately 6 months.
    *   *Mild to moderate disease:* HAART alone, intralesional [[vinblastine]], cryotherapy, or local irradiation.
    *   *Severe disease (Visceral involvement, severe edema):* Systemic chemotherapy (e.g., liposomal doxorubicin).
*   **Immunosuppression-associated KS (e.g., organ transplant recipients):**
    *   Reduction of immunosuppression is the first step.
    *   Switching the patient's immunosuppressive regimen from a calcineurin inhibitor to **[[sirolimus]]** (an mTOR inhibitor) often results in the remarkable regression of KS lesions.

***

### 💡 Fun Mnemonic to Remember HHV 6, 7, and 8
**"6 Roses, 7 Pine Trees, and 8 Knots of Vessels"**
*   **6 Roses:** HHV-**6** causes **Rose**ola infantum (Sixth disease).
*   **7 Pine Trees:** HHV-**7** causes Pityriasis rosea, which distributes in a **Pine (Christmas) Tree** pattern.
*   **8 Knots of Vessels:** HHV-**8** causes **K**aposi sarcoma (a vascular/vessel tumor).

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
