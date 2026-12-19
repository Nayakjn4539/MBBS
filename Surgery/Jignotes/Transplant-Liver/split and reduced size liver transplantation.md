---
status: pending
tags: []
subject: Surgery
topic: Transplant-Liver
up: 453
---

# split and reduced size liver transplantation

# Split and Reduced-Size Liver Transplantation

## Overview and Definitions

The shortage of suitable donor organs has led to the development of techniques to maximize the utility of available liver allografts. These techniques rely on the segmental anatomy of the liver and its remarkable capacity for regeneration.

*   **Split Liver Transplantation (SLT):** A single deceased donor liver is divided into two functioning grafts to be implanted into two different recipients (usually one adult and one child, or rarely two adults).
*   **Reduced-Size Liver Transplantation (RSLT):** A large donor liver is surgically reduced in size to fit a smaller recipient (usually a child). The remaining portion of the liver is discarded. This technique addresses size mismatch but does not increase the donor pool.

## Anatomical Basis
Understanding Couinaud's segments is crucial for these procedures. The liver is divided into functional units, each with its own vascular inflow (hepatic artery and portal vein), outflow (hepatic vein), and biliary drainage.

> [!warning] Diagram Alert
> Couinaud's liver segments showing the functional division along Cantlie's line and the segments I through VIII

*   **Left Lateral Segment:** Comprises **Segments II and III**.
*   **Left Lobe:** Comprises **Segments II, III, and IV**.
*   **Right Lobe:** Comprises **Segments V, VI, VII, and VIII**.
*   **Extended Right Lobe:** Comprises **Segments I, and IV, V, VI, VII, VIII**.

## Split Liver Transplantation (SLT)

This procedure optimizes the use of good-quality cadaveric organs.

### Types of Splits
1.  **Adult/Child Split (Classic):**
    *   The liver is divided into a **Left Lateral Segment (Segments II, III)** for a paediatric recipient.
    *   The remaining **Extended Right Lobe (Segments I, IV–VIII)** is used for an adult recipient.
2.  **Adult/Adult Split (Full Split):**
    *   The liver is split into a **Right Lobe (Segments V–VIII)** and a **Left Lobe (Segments II–IV)**.
    *   Used for a smaller adult or large child and an average-sized adult. This is technically more demanding and less common.

### Techniques of Splitting
Splitting can be performed in two settings:

| Feature | **Ex Situ Splitting** (Bench Splitting) | **In Situ Splitting** |
| :--- | :--- | :--- |
| **Timing** | Performed on the "back-bench" after the liver has been retrieved from the donor and perfused with cold preservation solution. | Liver transection is performed in the donor body while the heart is still beating, similar to [[living donor liver transplantation]]. |
| **Haemostasis** | More difficult to achieve perfect haemostasis on the cut surface prior to implantation. | Haemostasis on the cut surface is obtained during the donor procedure. |
| **Ischaemia Time** | Increases cold ischaemia time as dissection occurs after retrieval. | Reduces cold ischaemia time; facilitates prompt transport to different centers if recipients are in different locations. |
| **Outcomes** | Standard approach historically. | Superior outcomes reported regarding blood loss and biliary complications. |

## Reduced-Size Liver Transplantation

*   **Indication:** Used when a small child requires a transplant, but only a size-mismatched adult liver is available, and there is no second recipient for a split procedure.
*   **Procedure:** The liver is resected on the back bench. Usually, the larger right lobe is removed, and the left lateral segment (II and III) or left lobe is implanted.
*   **Disadvantage:** A large portion of viable functional liver tissue is discarded ("wastage"). However, it is life-saving for the pediatric recipient facing mortality on the waiting list.

## Living Donor Liver Transplantation (LDLT)

While distinct from cadaveric splitting, LDLT utilizes similar anatomical principles.

*   **Paediatric Recipient:** Usually receives the **Left Lateral Segment (II, III)** from an adult parent/donor.
*   **Adult Recipient:** Usually requires the **Right Lobe (V–VIII)** from the donor to ensure adequate hepatic mass.
*   **Donor Safety:** The remnant liver mass in the donor must be kept >30% of the whole liver to allow for safe regeneration and prevent donor liver insufficiency.

## Critical Volume Calculations

To prevent **Small-for-Size Syndrome** (in recipient) or liver failure (in donor), precise volume calculations are mandatory.

*   **Graft-to-Recipient Weight Ratio (GRWR):** The ideal GRWR must be **>0.8%**. A ratio of <0.8% increases the risk of graft failure.
*   **Graft Volume/Standard Liver Volume (GV/SLV):** The graft should ideally be **>35–40%** of the recipient's estimated standard liver volume.

## Technical Complications

Split and reduced-size grafts are anatomically variant and technically more complex than whole organ transplants.

1.  **Biliary Complications:** Higher incidence in split/LDLT grafts. This includes cut surface leaks and anastomotic strictures. The bile ducts are small, often requiring multiple anastomoses.
2.  **Vascular Thrombosis:** Hepatic artery thrombosis is a significant risk, particularly in pediatric split grafts due to the small caliber of vessels.
3.  **Bleeding:** Can occur from the large raw surface area (cut surface) of the liver parenchyma.

## Advantages and Disadvantages Summary

| Procedure | Advantages | Disadvantages |
| :--- | :--- | :--- |
| **Split Liver** | Expands donor pool (1 liver = 2 lives); reduces waiting list mortality. | Technically complex; higher rate of biliary complications; requires high-quality donor liver. |
| **Reduced-Size** | Allows transplant in small children using adult organs when pediatric donors are scarce. | Wastes viable liver tissue; does not expand the donor pool. |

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
