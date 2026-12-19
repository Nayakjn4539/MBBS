---
status: pending
tags: []
subject: Pathology
topic: Liver And Gall Bladder
up: 653
---


# Focal Nodular Hyperplasia (FNH)

### Etiology and Pathogenesis
* The exact etiology of focal nodular hyperplasia is currently unknown. 
* It is a tumour-like nodule that is most commonly seen in women with a history of taking [[oral contraceptives]].

> [!warning] Diagram Alert
> gross and microscopic appearance of focal nodular hyperplasia showing a well-demarcated subcapsular nodule with a central stellate fibrous scar radiating into the hepatic parenchyma

### Gross Pathology
* **Appearance:** Presents as a well-demarcated tumour-like nodule.
* **Location:** Typically found situated underneath the Glisson's capsule of the liver.
* **Number and Size:** The nodules can be single or multiple, usually measuring about 5 cm in diameter.
* **Color:** The cut surface is tan-yellow or may appear bile-stained.
* **Hallmark Feature:** The sectioned surface characteristically displays a prominent central fibrous scar.

### Microscopic Pathology
* **Architecture:** The lesion is composed of collagenous septa that radiate outward from the central fibrous scar.
* **Hepatocyte Nodules:** These radiating septa divide and separate nodules composed of normal-appearing [[Bilirubin Metabolism|hepatocytes]].
* **Vascular and Biliary Structures:** The nodules characteristically lack normal portal triads and central hepatic veins.
* **Inflammatory Infiltrate:** The fibrous septa typically contain a prominent lymphocytic infiltrate.
* **Cellular Inclusions:** Mallory bodies (also known as alcoholic hyaline or intracellular hyaline), which are composed of intermediate filaments, can be found within the hepatocytes in this condition.

### Diagnostic Summary Table

| Feature | Description |
| :--- | :--- |
| **Associated Risk Factor** | Use of oral contraceptives in women. |
| **Classic Gross Finding** | Well-demarcated nodule with a central fibrous scar. |
| **Classic Microscopic Finding**| Nodules of normal hepatocytes separated by collagenous septa radiating from a central scar. |
| **Missing Structures** | Lacks normal portal triads and central hepatic veins. |
| **Specific Inclusions** | Presence of Mallory bodies (intracellular hyaline). |

### Mnemonic for Mallory Hyaline Bodies
A helpful way to remember the conditions associated with Mallory bodies (which includes focal nodular hyperplasia) is the mnemonic **New Indian WATCH**:
* **N** - Nonalcoholic steatohepatitis (NASH).
* **Indian** - Indian childhood cirrhosis.
* **W** - [[Wilson's disease]].
* **A** - [[Alcoholic liver disease]] (ALD) (most common).
* **T** - Tumors ([[Hepatocellular carcinoma]]).
* **C** - [[Chronic Liver Disease|Cirrhosis]] (Primary biliary cirrhosis).
* **H** - Hyperplasia (**Focal nodular hyperplasia**).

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
