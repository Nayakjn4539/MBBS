---
status: pending
tags: []
subject: Surgery
topic: Surgical Instruments
up: 490
---
# Instruments used in Skin Grafting

Skin grafting requires specialized instruments designed to harvest skin of varying thickness and to process it for application onto the recipient bed. The instruments can be broadly classified into harvesting instruments (dermatomes) and processing instruments.

## 1. Skin Graft Harvesting Instruments (Dermatomes)

A dermatome is an instrument used to produce thin slices of skin from a donor area to use for making skin grafts.

### A. Manual Dermatomes (Knives)

These rely on the surgeon's manual control for the speed and steadiness of the harvest.

**1. Humby’s Knife**
*   **Description:** This is the classic knife used for harvesting Split Thickness Skin Graft (STSG).
*   **Mechanism:** It consists of a roller attached to the handle. The distance between the roller and the blade determines the thickness of the graft.
*   **Usage:**
    *   The roller flattens the skin ahead of the cutting blade.
    *   The surgeon uses a "sawing" or to-and-fro motion to harvest the graft.
*   **Adjustment:** Calibration screws at the sides allow the surgeon to adjust the gap between the roller and the blade, thereby controlling the graft thickness.

> [!warning] Diagram Alert
> Drawing of Humby's knife showing the handle, the disposable blade, the roller, and the calibration screws

**2. Watson’s Modification (Watson’s Knife)**
*   **Description:** A modification of the Humby’s knife.
*   **Key Difference:** It has a smooth, fixed bar (guard) instead of a moving roller.
*   **Advantage:** It is generally considered lighter and easier to handle and adjust compared to the original Humby's knife. The fixed guard minimizes the friction and drag associated with a rolling mechanism.

**3. Silver’s Miniature Skin Graft Knife**
*   **Description:** A smaller instrument designed to hold a standard sterile razor blade.
*   **Indication:** Used for harvesting small grafts (e.g., for finger defects, small ulcers) under local anaesthesia.
*   **Mechanism:** A specialized device holds a razor blade; the surgeon controls depth manually.

### B. Powered Dermatomes

These instruments use electricity or compressed air to drive the blade, allowing for consistent thickness and harvesting from difficult areas.

**1. Electric/Air-Driven Dermatome (e.g., Brown’s Dermatome)**
*   **Mechanism:** The blade oscillates rapidly (side-to-side) powered by a motor.
*   **Advantages:**
    *   Provides grafts of uniform thickness.
    *   Requires less physical effort from the surgeon.
    *   Can harvest from anatomically difficult areas (e.g., thorax, abdomen) where a knife might be cumbersome.
*   **Calibration:** The thickness is set via a dial on the side of the instrument.

### C. Drum Dermatomes (Reese, Padgett)
*   **Description:** Less commonly used today. Involves a large semi-cylindrical drum.
*   **Mechanism:** The skin is glued to the drum surface using a special adhesive, and a blade moves back and forth to cut the skin as the drum is rotated.
*   **Indication:** Historically used for precise thickness grafts.

## 2. Auxiliary Instruments for Harvesting

**1. Wooden Boards (Skin Stretching Boards)**
*   **Function:** Used by the assistant to apply counter-traction.
*   **Technique:** One board is placed ahead of the knife and one behind. They flatten the subcutaneous surface and create tension, making the skin firm for easier cutting.

**2. Lubricants**
*   **Substance:** Liquid paraffin or saline.
*   **Function:** Applied to the donor site and the blade/roller to reduce friction and allow smooth gliding of the instrument.

## 3. Skin Graft Mesher

Once the skin is harvested, it is often processed to increase its surface area.

*   **Function:** The harvested skin sheet is passed through the mesher mechanism which cuts multiple parallel slits in a staggered pattern.
*   **Advantages of Meshing:**
    *   **Expansion:** Allows the graft to cover a larger surface area (ratios of 1:1.5, 1:3, or 1:6).
    *   **Drainage:** The fenestrations allow blood and serum (seroma/hematoma) to escape from the wound bed, preventing graft lift-off.
    *   **Conformity:** Helps the graft conform to irregular surfaces.

> [!warning] Diagram Alert
> Illustration of a skin graft mesher and the resulting "fishnet" pattern of a meshed skin graft

## 4. Fixation Instruments

Once the graft is placed on the recipient site, it must be secured.

*   **Sutures:** Usually polypropylene or silk, or absorbable sutures like Vicryl or Monocryl.
*   **Surgical Staples:** Stainless steel staples are quick and effective for securing large grafts.
*   **Fibrin Glue:** Tissue adhesives can be used to fix the graft without sutures.

### Comparison of Harvesting Instruments

| Feature | Humby's/Watson's Knife | Powered Dermatome |
| :--- | :--- | :--- |
| **Power Source** | Manual (Surgeon's hand) | Electric or Compressed Air |
| **Blade Motion** | To-and-fro (Sawing) | Rapid Oscillation |
| **Skill Required** | High (Dependent on hand stability) | Moderate (easier to maintain thickness) |
| **Consistency** | Variable (Operator dependent) | Very Uniform |
| **Cost** | Low | High |
| **Best Use** | Routine STSG, resource-limited settings | Large surface areas, precise thickness |

---
**Mnemonic for Factors Affecting Graft Take:**
**S.H.E.A.R.**
*   **S**epsis (Streptococcus is most dangerous)
*   **H**ematoma (lifts graft off bed)
*   **E**xudate
*   **A**rterial supply poor (poor bed)
*   **R**ubbing/Movement (Shearing forces)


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
