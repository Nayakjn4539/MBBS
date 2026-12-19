---
status: pending
tags: []
subject: Biochemistry
topic: Carbohydrate Chemistry
up: 164
---

# Deoxy sugars

### Definition and Chemistry
Deoxy sugars are a specialized class of modified [[monosaccharides]] in which one or more oxygen atoms of the hydroxyl (-OH) groups have been removed, leaving only a hydrogen atom in its place. In terms of chemical structure, a -CHOH or -CH2OH group is converted into a -CH2 or -CH3 group.

### General Properties
*   **Reactivity:** Due to the loss of specific oxygen atoms, the typical chemical reactivity of the sugar is altered. For instance, specific deoxy sugars will not reduce standard reagents and fail to form osazone crystals.
*   **Structural Role:** They act as crucial building blocks for complex macromolecules rather than primarily serving as metabolic fuels.

### Biologically Important Deoxy Sugars
The body utilizes several deoxy sugars for critical structural and functional roles. 

| Deoxy Sugar | Chemical Identity | Biological Significance |
| :--- | :--- | :--- |
| **2-Deoxy-D-ribose** | Oxygen is removed from the C-2 position of D-ribose | The fundamental structural sugar component of the backbone of [[DNA]] (Deoxyribonucleic acid). |
| **L-Fucose** | 6-deoxy-L-galactose | A vital component of [[blood group antigens]], as well as various [[glycoproteins]] and [[glycolipids]]. |
| **L-Rhamnose** | 6-deoxy-L-mannose | An important structural component predominantly found in plant polysaccharides. |
| **2-Deoxy glucose** | Oxygen is removed from the C-2 position of glucose | Used experimentally as a competitive inhibitor of glucose metabolism. |

> [!warning] Diagram Alert
> chemical structure comparison showing the removal of oxygen at the C-2 position between D-ribose and 2-deoxy-D-ribose

### Laboratory and Clinical Application
*   **Feulgen staining**: This is a specific histochemical staining reaction used by pathologists and researchers to identify 2-deoxy sugars (and therefore DNA) in tissue sections. 
*   **Mechanism:** The test relies on the specific reaction of 2-deoxy-sugars with Schiff's reagent, where the dye Fuchsine is typically decolorized by sulfurous acid and regains a magenta color upon reacting with the aldehyde groups exposed from the deoxy sugars.

### Mnemonic
To remember the locations and roles of the key deoxy sugars, remember **"F**rank **B**loods **D**eeply **D**own":
*   **F**ucose = **B**lood (blood group antigens)
*   **D**eoxyribose = **D**NA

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
