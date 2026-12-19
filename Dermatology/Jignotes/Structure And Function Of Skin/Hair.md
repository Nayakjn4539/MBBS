---
status: pending
tags: []
subject: Dermatology
topic: Structure And Function Of Skin
up: 4
---

# Hair

### Anatomy of Hair
Hair is an ectodermal appendage that serves as a defining feature of mammals, providing mechanical protection, sensory function, and thermal regulation. 

#### Longitudinal Anatomy
The hair structure can be divided vertically into three main parts:
*   **Hair shaft**: The portion of the hair that is visible above the skin surface.
*   **Hair follicle**: The portion of the hair embedded within the skin.
*   **Hair bulb**: The distended, deepest part of the follicle containing the germinative matrix cells.

The hair follicle is further divided into specific segments based on the attachment of the arrector pili muscle and the sebaceous gland:
1.  **Infundibulum**: The upper portion extending from the surface opening to the sebaceous duct.
2.  **Isthmus**: The segment lying between the sebaceous duct and the insertion of the arrector pili muscle.
3.  **Stem**: The lower portion extending from the arrector pili muscle to Adamson's fringe.
4.  **Bulb**: The lowest part below Adamson's fringe, encasing the dermal papilla.

#### Cross-Sectional Anatomy
From the center of the hair shaft extending outwards, the cross-sectional layers are:
*   **Medulla**: The central core, which is present in terminal hair but absent in vellus hair.
*   **Cortex**: Surrounds the medulla in terminal hair and forms the bulk of the hair structure. 
*   **Cuticle of hair**: The outermost cover of the hair shaft consisting of scale-like cells.

Surrounding the hair shaft, the follicular sheaths from within outwards are:
1.  **Inner root sheath (IRS)**: Consists of three layers:
    *   *Cuticle of the inner root sheath*
    *   *Huxley's layer*
    *   *Henle's layer*
2.  **Outer root sheath (ORS)** 
3.  **Glassy membrane**
4.  **Connective tissue sheath**

> [!warning] Diagram Alert
> Longitudinal and cross-sectional anatomy of the hair follicle detailing the shaft, inner and outer root sheaths, and the hair bulb

#### Hair Follicle Stem Cells
*   **Location**: Found in the **bulge area**, which anatomically corresponds to the attachment site of the arrector pili muscle.
*   **Characteristics**: These are multipotent stem cells crucial for the regeneration of the hair follicle during the hair cycle.
*   **Clinical Significance**: Irreversible damage to the bulge area results in permanent scarring alopecia.

### Types of Hair
Humans possess three distinct types of hair based on their morphology, location, and stage of development:

| Hair Type | Characteristics | Clinical Significance / Location |
| :--- | :--- | :--- |
| **Lanugo hair** | Fine, soft, unmedullated hair. | Seen in the [[Human Chorionic Gonadotropin\|fetus]] and typically shed *in-utero*. Rarely retained in conditions like congenital hypertrichosis lanuginosa. |
| **Vellus hair** | Fine, short, nonmedullated, and soft. The hair bulb is located in the reticular dermis. | Covers most of the body surface (glabrous skin). |
| **Terminal hair** | Long, coarse, medullated, and thick. The hair bulb is located deeper in the subcutaneous tissue. | Found on the scalp, eyebrows, eyelashes, beard, axillae, and pubic regions. |

### Physiology of Hair (The Hair Cycle)
The normal human hair undergoes continuous, asynchronous cyclic phases of growth, involution, and rest. The cycle is regulated by various signaling pathways and consists of the following phases:

1.  **Anagen phase** (*Growth Phase*):
    *   The active growing stage where the hair matrix cells rapidly divide.
    *   Determines the ultimate length of the hair.
    *   Approximately 90% of scalp hairs are in this phase at any given time.
2.  **Catagen phase** (*Transition/Involution Phase*):
    *   The transition stage where hair growth ceases.
    *   The follicle shrinks and detaches from the dermal papilla.
3.  **Telogen phase** (*Resting Phase*):
    *   The resting stage where the club hair remains dormant in the follicle.
    *   Accounts for about 10% of scalp hairs.
4.  **Exogen phase** (*Shedding Phase*):
    *   The active shedding of the telogen hair (also known as teloptosis).
5.  **Kenogen**:
    *   The lag period or empty follicle interval between the shedding of the telogen hair and the emergence of a new anagen hair.

*Mnemonic for the primary Hair Cycle phases:* **ACT** – **A**nagen (Active growth), **C**atagen (Changes/transition), **T**elogen (Terminal/resting).

> [!warning] Diagram Alert
> The phases of the hair growth cycle illustrating anagen, catagen, telogen, and exogen stages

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
