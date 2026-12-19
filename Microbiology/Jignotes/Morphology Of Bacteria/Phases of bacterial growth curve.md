---
status: pending
tags: 
subject: Microbiology
topic: Morphology Of Bacteria
up: 45
---
# Phases of bacterial growth curve

### Bacterial Growth Curve

When a bacterium is introduced into a closed liquid culture medium (batch culture), it follows a predictable pattern of growth and multiplication. If the logarithm of the viable count of bacteria is plotted against time, a characteristic [[Phases of bacterial growth curve#Bacterial Growth Curve|bacterial growth curve]] is obtained.

> [!warning] Diagram Alert
> line graph plotting the logarithm of viable bacterial count on the y-axis against time on the x-axis, illustrating the four sequential phases of bacterial growth: lag phase, log phase, stationary phase, and decline phase

The growth curve is fundamentally divided into four distinct phases:

#### 1. Lag Phase

The `lag phase is the initial period of adaptation following the introduction of bacteria into a new environment.

- **Cellular Activity:** There is no bacterial division, but the cells are highly metabolically active.
- **Cell Size:** Bacteria attain their maximum cell size during this phase.
- **Metabolic Build-up:** Cells accumulate the necessary [[Enzyme|enzymes]], `metabolites, and intermediates required for subsequent multiplication.
- **Counts:** Both the `viable count` and the `total count remain flat.
- **Duration:** The length of this phase depends on the species, the size of the inoculum, and the environmental conditions.

#### 2. Log (Exponential) Phase

The `log phase is characterized by active and rapid multiplication.

- **Cellular Activity:** Bacteria divide by `binary fission, increasing their numbers exponentially (by geometric progression).
- **Cell Size:** Cells are smaller in size compared to the lag phase.
- **Staining Properties:** Bacteria are uniformly stained, making this the ideal time to perform a `Gram stain and other biochemical reactions.
- **Counts:** Both the `viable count` and the `total count` rise steadily.

#### 3. Stationary Phase

After the rapid multiplication in the log phase, bacterial growth ceases almost completely.

- **Causes:** Growth halts due to the exhaustion of nutrients, the accumulation of toxic products, and the release of `autolytic enzymes.
- **Cellular Balance:** The number of newly formed progeny cells perfectly balances the number of dying cells.
- **Counts:** The `viable count` remains flat (stationary), but the `total count` continues to rise as dead bacteria accumulate.
- **Staining Properties:** Bacteria become Gram-variable and exhibit irregular staining due to the presence of intracellular `storage granules.
- **Key Pathological Events:** This phase is critical because `sporulation occurs, and bacteria produce [[Mechanisms of Bacterial Injury#Exotoxins|exotoxins]], `bacteriocins, and `antibiotics.

#### 4. Phase of Decline (Death Phase)

In the `decline phase, the bacterial population begins to drop drastically.

- **Cellular Activity:** Bacteria stop dividing completely, and cell death continues at a rapid rate.
- **Causes:** Severe depletion of nutrients and overwhelming accumulation of toxic products.
- **Counts:** The `viable count` falls steadily, while the `total count` remains flat because dead cells are still counted.
- **Morphological Changes:** Bacteria undergo severe structural degradation, leading to the appearance of `involution forms (abnormal, distorted shapes).

### Summary of the Phases of Bacterial Growth

| Growth Phase         | Bacterial Division | Bacterial Death | Total Count | Viable Count | Key Characteristics                                            |
| :------------------- | :----------------- | :-------------- | :---------- | :----------- | :------------------------------------------------------------- |
| **Lag Phase**        | No                 | No              | Flat        | Flat         | Maximum cell size; accumulation of `enzymes` and `metabolites` |
| **Log Phase**        | Yes                | No              | Raises      | Raises       | Small cells; uniform staining; metabolically active            |
| **Stationary Phase** | Yes                | Yes             | Raises      | Flat         | Gram-variable; production of `exotoxins` and [[spores]]        |
| **Decline Phase**    | No                 | Yes             | Flat        | Falls        | Cell death exceeds formation; `involution forms` present       |

> **Mnemonic for Bacterial Growth Phases and Events:**
> **L**azy **L**oggers **S**top **D**rinking
>
> - **L**azy = **Lag phase** (No division, getting ready / adapting)
> - **L**oggers = **Log phase** (Working hard, exponential division)
> - **S**top = **Stationary phase** (Work stops, making `spores` & `exotoxins`)
> - **D**rinking = **Decline phase** (Dying off, `involution forms` appear)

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
