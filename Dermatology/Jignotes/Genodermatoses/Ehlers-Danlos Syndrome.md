---
status: pending
tags: []
subject: Dermatology
topic: Genodermatoses
up: 242
---

# Ehlers-Danlos Syndrome

Ehlers-Danlos syndrome (EDS) represents a heterogeneous group of inherited connective tissue disorders characterized by abnormalities in the synthesis or structure of [[Alveolar-Capillary Membrane|collagen]]. 

#### Pathogenesis and Genetics
Historically, the disorder was divided into 10 numeric types, but it has since been reclassified into groupings based on a combination of specific clinical signs, symptoms, and genetic mutations. 

*   **Classical EDS (formerly Types I and II):** These numeric types were combined because they share identical mutations. The condition is primarily inherited in an autosomal dominant pattern.
*   **Implicated Genes:** Classical EDS is most frequently associated with mutations in the genes encoding for collagen type V and collagen type I, specifically COL5A1, COL5A2, and COL1A1. 
*   **Tenascin-X Variant:** A distinct form of classical EDS is caused by mutations in the tenascin-X gene (TNX), which unlike the others, follows an autosomal recessive pattern.
*   **Type IX Reclassification:** Formerly known as Type IX EDS, this condition has been reclassified as occipital horn syndrome (identical to X-linked cutis laxa) and is caused by a mutation in the copper-binding gene ATP7A.

#### Clinical Features
**Cutaneous Manifestations**
*   **Skin hyperextensibility:** The skin can be stretched significantly—acting like a rubber band—and snaps back with equal resilience. This rubbery elasticity is most pronounced on the elbows, neck, and the sides of the abdomen.
*   **Skin Texture:** The integument has a distinctly velvety appearance and feels similar to wet chamois cloth.

**Wound Healing and Scarring**
*   **Fish-mouth wounds:** Due to extreme tissue fragility, even minor trauma can cause the skin to split open widely, producing gaping wounds that often cover large underlying hematomas.
*   **Cigarette paper scars:** Wound healing is characteristically poor. Trauma over bony prominences (such as the shins, knees, hands, and elbows) results in extremely thin, papyraceous, and atrophic scars.

**Subcutaneous Nodules**
Two classic types of nodules frequently develop in patients with EDS:
1.  **Molluscoid pseudotumors:** Soft, fleshy nodules that predominantly appear over easily traumatized areas, such as the ulnar forearms and the shins.
2.  **Spheroids:** Hard, calcified subcutaneous nodules measuring 2–8 mm. They are most commonly found on the legs and are believed to represent areas of fat necrosis.

> [!warning] Diagram Alert
> drawing comparing the clinical appearance of fleshy molluscoid pseudotumors on the forearm versus calcified spheroids on the lower leg

**Other Clinical Signs**
*   **Gorlin's sign:** The unique ability to touch the tip of the nose with the tongue. This hypermobility trait is seen in approximately 50% of patients with EDS, compared to only 10% in the unaffected population.

#### Systemic Manifestations
While skin and joints are heavily affected, internal tissues reliant on collagen can also fail:
*   **Cardiovascular:** Aortic root dilation is seen in up to 20% of patients and is more commonly observed in Types I and II than in Type III. 
*   **Gastrointestinal:** Life-threatening intestinal perforations are a hallmark of **EDS Type IV** (the vascular subtype).

#### Histopathology
*   Routine staining may reveal collagen fibers that appear abnormally thin.
*   **Key finding:** There is a profound reduction of Factor XIIIa-positive dermal dendrocytes within the adventitial dermis, and these cells are almost entirely absent in the reticular dermis.

#### Classification and Key Features

| **EDS Subtype** | **Inheritance** | **Genetics & Key Clinical Highlights** |
| :--- | :--- | :--- |
| **Classical (Types I & II)** | Autosomal Dominant | Mutations in COL5A1, COL5A2, COL1A1. Hyperextensible skin, fish-mouth wounds, cigarette paper scars, molluscoid pseudotumors, and spheroids. |
| **Classical (Tenascin-X)** | Autosomal Recessive | Defect in tenascin-X. Phenotypically resembles the classical dominant type. |
| **Hypermobility (Type III)** | Autosomal Dominant | Severe joint hypermobility. Lower risk of aortic root dilation compared to Types I and II. |
| **Vascular (Type IV)** | Autosomal Dominant | Prone to severe internal complications including intestinal perforations and arterial ruptures. |
| **Occipital Horn Syndrome** | X-Linked Recessive | Formerly Type IX. Identical to X-linked cutis laxa. Defect in ATP7A. |

#### Management and Treatment
*   **Trauma Avoidance:** The cornerstone of management is extensive counseling to avoid physical trauma, given the severe poor wound healing and tissue fragility.
*   **Surgical Challenges:** Surgical intervention is notoriously difficult due to tissue friability. For example, intestinal perforations seen in vascular EDS (Type IV) have been managed using porcine small intestine submucosal grafts. However, invasive cardiovascular procedures generally do not yield improved outcomes in severe cases.
*   **Future Therapies:** Matrix metalloproteinase inhibitors are currently under investigation as potential therapeutic agents because they can induce changes in connective tissue remodeling.

#### Mnemonic
To easily recall the most highly tested clinical features of Classical EDS, remember the word **FISH**:
*   **F**ish-mouth wounds (gaping wounds with hematomas)
*   **I**nternal complications (aortic root dilation, perforations in vascular types)
*   **S**pheroids, **S**cars (cigarette-paper thin), and **S**oft skin (velvety/chamois-like)
*   **H**yperextensibility of the skin and joints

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
