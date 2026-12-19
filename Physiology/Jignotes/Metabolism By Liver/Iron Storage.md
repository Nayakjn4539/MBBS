---
status: pending
tags: []
subject: Physiology
topic: Metabolism By Liver
up: 752
---

# Iron Storage

### Iron Storage in the Liver

**Overview of Body Iron Distribution**
* The total quantity of [[iron]] in the average human body is approximately **4 to 5 grams**.
* While the majority of this iron (about 65%) is utilized in [[hemoglobin]], **15% to 30% is reserved as storage iron**.
* The primary sites for this storage are the reticuloendothelial system and the liver parenchymal cells, specifically the [[Bilirubin Metabolism|hepatocytes]]. 

**Mechanism of Hepatic Iron Storage**
* **Uptake:** When there is excess iron circulating in the [[Blood|blood plasma]], it is transported by the protein [[Iron\|transferrin]] and deposited heavily into the hepatocytes of the liver.
* **Binding to Apoferritin:** Within the cell [[cytoplasm]], the imported iron combines reversibly with a large protein known as apoferritin (which has a molecular weight of about 460,000).
* **Formation of Ferritin:** The combination of iron radicals with apoferritin forms [[Iron Storage|ferritin]]. Because apoferritin can bind varying quantities of iron in clusters, ferritin serves as a highly adaptable storage molecule.

> [!warning] Diagram Alert
> Flowchart illustrating iron transport via transferrin from the blood into hepatocytes, its binding with apoferritin to form ferritin, and the conversion to hemosiderin during states of iron excess

**Forms of Stored Iron**
1. **Ferritin (Primary Storage Form):**
   * Consists of small, widely dispersed particles in the cytoplasm that typically require an electron microscope to visualize.
   * This is the soluble, readily available form of storage iron.
2. **Hemosiderin (Secondary Storage Form):**
   * Formed when the total quantity of iron in the body exceeds the capacity of the apoferritin storage pool.
   * Consists of extremely insoluble, large clusters of iron that can easily be seen with a standard light microscope.
   * Often forms as aggregates within lysosomal membranes, creating deposits that can contain as much as 50% iron.

**Physiological Function: The Blood Iron Buffer**
* The apoferritin-ferritin system in the liver functions as a critical **blood iron buffer** and iron storage medium.
* **Sequestration:** It rapidly absorbs and safely stores extra quantities of iron from the body fluids to prevent toxicity.
* **Release:** When circulating iron levels drop, ferritin readily releases its stored iron back into the circulation to maintain physiological homeostasis and support processes like [[erythropoiesis]].

**Mnemonic for Iron Storage Progression**
* *To remember the sequence of iron storage:* **A**lways **F**ind **H**eavy **I**ron!
   * **A**poferritin (The empty carrier protein)
   * **F**erritin (The primary, soluble storage form)
   * **H**emosiderin (The overflow, insoluble storage form)
   * **I**ron (The element being buffered)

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
