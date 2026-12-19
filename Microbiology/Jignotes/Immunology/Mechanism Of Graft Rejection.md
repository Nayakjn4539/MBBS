---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 403
---

# Mechanism Of Graft Rejection

[[Keratoplasty#Graft Rejection|Graft rejection]] is principally driven by a T cell-mediated immune response directed against alloantigens expressed on the cells of the transplanted tissue, primarily targeting the [[Major Histocompatibility Complex]] (MHC) molecules. The immune system recognizes the foreign donor MHC molecule along with its associated peptide ligand presented within the cleft of the MHC molecule. 

The overall process of graft rejection is divided into two sequential stages: the **Sensitization Phase** and the **Effector Phase**.

---

#### 1. Sensitization Phase
During this initial phase, the alloantigens (primarily graft MHC molecules) are presented to the recipient's [[T cells]]. The presentation of these antigens to the recipient's [[helper T cells]] can occur via two distinct pathways:

*   **Direct Pathway of Alloantigen Presentation**
    *   Many graft tissues naturally contain their own [[Antigen Presenting Cells|antigen-presenting cells]] (APCs), such as [[dendritic cells]], which are transplanted along with the graft into the recipient. 
    *   The allogeneic MHC molecules on the surface of the donor's APCs are directly recognized by and presented to the recipient's helper T cells.
    *   This pathway is primarily responsible for the majority of acute graft rejections that are mediated by cytotoxic T cells.

*   **Indirect Pathway of Alloantigen Presentation**
    *   This pathway mirrors the normal recognition of any foreign antigen by the host immune system.
    *   The graft cells are ingested and degraded by the recipient's own APCs.
    *   The donor alloantigens are processed and subsequently presented by the recipient's MHC molecules to the recipient's helper T cells.
    *   This pathway is largely responsible for chronic rejection, mediated by helper T cells via a specialized form of chronic delayed-type hypersensitivity reaction.

> [!warning] Diagram Alert
> flowchart showing the direct versus indirect pathways of alloantigen presentation to host T cells

**Table: Comparison of Direct and Indirect Alloantigen Presentation**

| Feature | Direct Pathway | Indirect Pathway |
| :--- | :--- | :--- |
| **Origin of APC** | Donor (Transplanted with graft) | Recipient (Host) |
| **MHC Presenting Antigen** | Allogeneic MHC molecules | Recipient MHC molecules |
| **Primary Rejection Type** | Acute graft rejection | Chronic graft rejection |
| **Primary Effector Cells** | Cytotoxic T cells | Helper T cells (chronic DTH) |

---

#### 2. Effector Phase
In this phase, the actual immune destruction of the graft takes place due to the activation of the recipient's T cells, [[B lymphocytes]], and [[macrophages]]. Both cellular and humoral components play a role.

**Cell-Mediated Mechanisms:**
*   Activated helper T lymphocytes play a central role by stimulating cytotoxic T lymphocytes and macrophages.
*   Cytotoxic T cells directly attack and lyse the foreign target cells.
*   A delayed-type hypersensitivity reaction (Type IV hypersensitivity) is mediated by activated macrophages and helper T cells, contributing to tissue injury.

**Antibody-Mediated Mechanisms:**
*   [[Cytokines]] secreted by helper T cells activate [[B cells]] to produce alloantibodies.
*   While antibodies play a minor role in acute and chronic rejections, they take the lead role in initiating hyperacute graft rejections.
*   Antibody-mediated destruction of the graft occurs via two main routes:
    1.  **Complement-mediated lysis**.
    2.  **Antibody-dependent cell-mediated cytotoxicity** ([[Antibody-Dependent Cellular Cytotoxicity|ADCC]]), orchestrated by macrophages or [[Natural Killer cells]] (NK cells).

---

#### Types of Graft Rejection
Based on the timeline and underlying immune mechanism, graft rejection is classified into three distinct categories:

**1. Hyperacute Rejection**
*   **Onset:** Extremely rapid, manifesting within minutes following transplantation.
*   **Mechanism:** Mediated by pre-existing circulating antibodies (such as anti-ABO antibodies or anti-HLA antibodies) that are already present in the recipient's blood prior to transplantation.
*   **Pathology:** The antibodies rapidly bind to antigens on the graft endothelial cells. This interaction triggers intense complement activation, leading to severe [[thrombosis]], cellular infiltration, and rapid [[Tissue Necrosis|necrosis]] of the graft tissue.

**2. Acute Rejection**
*   **Onset:** Typically occurs over days to weeks post-transplantation.
*   **Mechanism:** Driven by both T cell-mediated immune responses (cellular) and the de novo production of alloantibodies (humoral). Current [[immunosuppressive therapy]] is primarily designed to prevent acute rejection by blocking the activation of alloreactive T cells.

**3. Chronic Rejection**
*   **Onset:** An indolent, slow-progressing form of graft damage that occurs over months to years, leading to progressive loss of graft function.
*   **Mechanism:** Driven predominantly by T cells that react against graft alloantigens and secrete cytokines. These cytokines stimulate the proliferation of [[Scleroderma|fibroblasts]] and vascular smooth muscle cells in the graft intima, essentially representing a specialized chronic delayed-type hypersensitivity reaction. Alloantibodies also contribute to the damage.
*   **Pathology:** Characterized by [[fibrosis]] and gradual narrowing of graft blood vessels, termed graft arteriosclerosis. It is largely refractory to current therapeutic options.

> [!warning] Diagram Alert
> timeline and pathogenesis comparing hyperacute, acute, and chronic graft rejection

> **Mnemonic to remember the sequence and mechanisms of Graft Rejection:**
> **HACk the Graft**
> *   **H**yperacute = **H**ours/minutes (Preformed **H**umoral antibodies)
> *   **A**cute = **A**fter days/weeks (**A**lloreactive T cells & Antibodies)
> *   **C**hronic = **C**hronic/months/years (**C**ytokines causing fibrosis & s**C**lerosis)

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
