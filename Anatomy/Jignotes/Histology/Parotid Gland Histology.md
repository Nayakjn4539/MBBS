---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 104
---

# Parotid Gland Histology

### General Organization and Stroma
The [[parotid gland]] is the largest of the [[salivary glands]]. It is structurally organized to support its primary function of saliva production and modification:
*   **Capsule:** It is completely surrounded by a dense connective tissue capsule formed by the investing layer of the deep cervical fascia. 
*   **Septa & Lobulation:** Connective tissue septa extend from this thick capsule to subdivide the glandular parenchyma into distinct lobes and lobules.
*   **Septal Contents:** These fibrous septa act as conduits carrying [[blood vessels]], lymphatic vessels, nerve fibers, and small ganglia into the depth of the gland.
*   **Adipose Tissue:** A hallmark histological feature of the parotid gland is the presence of a variable, but usually large, amount of intralobular adipose tissue (adipocytes) scattered diffusely among the acini.

### Parenchyma: Secretory Acini
The functional secretory units of the parotid are designed for a watery, protein-rich output.
*   **Acini Type:** The secretory end-pieces are almost exclusively serous acini; mucous acini or mucous tubules are exceedingly rare.
*   **Cellular Morphology:** The serous cells that make up these acini are pyramidal in shape and possess round, basally located nuclei. 
*   **Lumen:** The cells surround a very small central lumen.
*   **Contractile Support:** Star-shaped, contractile myoepithelial cells surround the individual acini. They lie situated between the epithelial serous cells and the basal lamina, contracting to aid in the expulsion of secretory products into the ductal system.

### The Duct System
The primary secretion is actively modified as it flows through a highly branched hierarchy of ducts. 

*Mnemonic for the flow of saliva through the duct system:* **I S**ee **E**verything (**I**ntercalated ➔ **S**triated ➔ **E**xcretory).

1.  **Intercalated Ducts:** These are the smallest intralobular ducts leading directly from the secretory acini and are lined by a simple low cuboidal epithelium.
2.  **Striated Ducts:** These connect the intercalated ducts to the larger interlobular ducts. They are lined by a [[simple columnar epithelium]] that exhibits prominent basal infoldings of the plasma membrane, giving them a distinct "striated" appearance under light microscopy.
3.  **Excretory Ducts (Interlobular and Lobar):** These ducts are located within the connective tissue septa. As the ducts increase in size, their epithelial lining gradually transitions from stratified cuboidal to [[stratified squamous epithelium]].
4.  **Main Duct:** The main excretory duct is Stenson's duct, which ultimately opens into the vestibule of the mouth opposite the upper second molar tooth.

> [!warning] Diagram Alert
> Histological section of the parotid gland showing densely packed serous acini, abundant intralobular adipocytes, and the distinct cross-sections of intercalated and striated ducts

### Differential Diagnosis: Parotid Gland vs. Pancreas
Both the parotid gland and the [[exocrine pancreas]] contain predominantly serous acini, making them look remarkably similar under the microscope. They can be differentiated using the following key features:

| Feature | Parotid Gland | [[Pancreas]] |
| :--- | :--- | :--- |
| **Striated Ducts** | Abundantly present | Completely absent |
| **[[Islets of Langerhans]]** | Absent | Present (pale-staining endocrine clusters) |
| **Centroacinar Cells** | Absent | Present (within the acini) |
| **[[Adipose Tissue]]** | Usually abundant and scattered | Typically sparse |

*Table data sourced from.*

### Applied Anatomy and Clinical Correlation
*   **Painful Swelling:** Inflammatory conditions of the gland, such as [[mumps]] (viral parotitis) or [[sialadenitis]], are extremely painful. This is due to the tight, unyielding nature of the parotid fascia (capsule) preventing tissue expansion.
*   **Neoplasms:** Benign epithelial tumors, such as an adenoma, commonly affect the parotid gland.
*   **Sialocele:** This is a localized, subcutaneous cavity containing saliva, frequently resulting from surgical trauma or infection to the parotid gland or its duct.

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
