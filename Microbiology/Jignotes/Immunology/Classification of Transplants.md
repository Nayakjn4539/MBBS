---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 399
---

# Classification of Transplants

Transplants or grafts are classified in several different ways based on the anatomical site, viability of the tissue, and the genetic relationship between the donor and the recipient. In the context of Immunology, the genetic relationship is the most critical factor determining graft acceptance or [[Keratoplasty#Graft Rejection|graft rejection]].

#### 1. Based on Genetic Relationship (Immunological Classification)
This is the most important classification in transplant immunology, as the degree of genetic disparity dictates the immune response against the transplantation antigens (such as the [[Major histocompatibility complex]] or HLA complex).

> [!warning] Diagram Alert
> flowchart showing the four types of grafts based on the genetic relationship between donor and recipient

*   **Autograft**: A piece of self-tissue transferred from one part of the body to another in the *same individual*.
    *   *Immune Response:* Completely accepted; no graft rejection occurs.
    *   *Examples:* Transferring healthy skin grafts to a burned area, or using healthy [[blood vessels]] to replace blocked coronary arteries (e.g., coronary bypass).
*   **Isograft** (or **Syngeneic graft**): A tissue transferred between *genetically identical individuals*.
    *   *Immune Response:* Usually accepted and survives without rejection.
    *   *Examples:* Tissue transplants or organ transplants between monozygotic twins (identical twins) or between highly inbred strains of animals.
*   **Allograft** (or **Homograft**): A tissue transferred between *genetically non-identical members* of the *same species*.
    *   *Immune Response:* Highly prone to allograft reaction and rejection due to genetic and antigenic incompatibility unless immunosuppressive drugs are used.
    *   *Examples:* Standard kidney transplant or heart transplant between two unrelated humans.
*   **Xenograft** (or **Heterograft**): A tissue transferred between members of *different species*.
    *   *Immune Response:* Rapidly and vigorously rejected by the recipient immune system.
    *   *Examples:* Transplanting a baboon heart or porcine heart valves into a human.

| Graft Type | Donor-Recipient Relationship | Genetic Match | Rejection Risk | Example |
| :--- | :--- | :--- | :--- | :--- |
| **Autograft** | Same individual | 100% identical | None | Skin graft for burns |
| **Isograft** | Genetically identical individuals | 100% identical | None | Graft between identical twins |
| **Allograft** | Same species, non-identical | Partial to poor | High | Human-to-human kidney transplant |
| **Xenograft** | Different species | Completely different | Very High | Pig-to-human valve transplant |

**Mnemonic to remember the genetic classification of grafts:**
**A**ll **I**ndividuals **A**ccept **X**-rays
*   **A**utograft
*   **I**sograft
*   **A**llograft
*   **X**enograft

#### 2. Based on the Anatomical Site of the Graft
This classification is based on whether the graft is placed in its natural location or an unnatural one within the body.

*   **Orthotopic grafts**: The tissue or organ is transplanted to its *anatomically normal site* in the recipient.
    *   *Examples:* Skin grafts placed on denuded skin, or a heart transplant replacing the diseased heart in the proper chest cavity.
*   **Heterotopic grafts**: The tissue or organ is transplanted to an *anatomically abnormal site*.
    *   *Examples:* Thyroid tissue transplanted into a subcutaneous pocket, or a transplanted [[kidney]] placed in the iliac fossa rather than its original retroperitoneal location.

#### 3. Based on the Viability of the Graft
This classification depends on whether the transplanted tissue needs to remain alive to perform its physiological function.

*   **Vital transplants** (or **Vital grafts**): The transplanted organs or tissues are *live grafts*. They are expected to survive, establish a blood supply, and function physiologically in the recipient.
    *   *Examples:* Kidney transplant, heart transplant, liver transplant.
*   **Static transplants** (or **Static grafts**): The transplanted tissues are *nonliving structures*. They do not need to be alive; they merely provide a mechanical framework or scaffolding on which the recipient's new tissue can grow and be laid down.
    *   *Examples:* [[Bone grafts]] or artery grafts.

#### 4. Based on the Organ or Tissue Transplanted
Simply categorized by the specific anatomical structure being replaced.
*   **Solid organ transplants**: Examples include the kidney, [[heart]], liver, and [[lung]].
*   **Tissue transplants**: Examples include skin grafts, bone marrow transplant, corneal transplants, and [[Cross Matching and Principles of Blood Transfusion|blood transfusion]].

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
