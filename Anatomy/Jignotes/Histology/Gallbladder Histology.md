---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 129
---

# Gallbladder Histology

### Overview
The gallbladder is a pear-shaped, mucomuscular sac responsible for the concentration and temporary storage of [[bile]] produced by the [[liver]]. It has a capacity of approximately 30 to 60 ml. From a histological perspective, the gallbladder shares some features with the gastrointestinal tract but lacks several characteristic layers, making it distinct under the microscope. 

> [!warning] Diagram Alert
> Cross-section of the gallbladder wall demonstrating the highly folded mucosa, absence of submucosa, randomly arranged fibromuscular coat, and Rokitansky-Aschoff sinuses

### Histological Layers
The wall of the gallbladder is composed of only three distinct layers: the mucosa, a fibromuscular coat, and an outer serosa or adventitia. Notably, the **submucosa** and **muscularis mucosae** are completely absent. 

#### 1. Mucosa
The innermost layer is highly folded into mucosal folds or rugae, giving it a honeycomb appearance in its nondistended state. These folds flatten out as the organ fills with bile. 
*   **Lining Epithelium:** The surface is lined by a [[simple columnar epithelium]]. The cells have basally placed, oval-shaped nuclei and pale eosinophilic cytoplasm. 
*   **Apical Surface:** The epithelial cells possess numerous apical [[microvilli]] that create a brush or striated border, which drastically increases the surface area for water and ion absorption, concentrating the bile up to ten-fold. 
*   **Absence of Goblet Cells:** Unlike the intestines, there are no [[goblet cells]] within the gallbladder epithelium.
*   **Lamina Propria:** Underlying the epithelium is a layer of loose connective tissue rich in fenestrated capillaries and lymphatic vessels. Occasional [[mucous glands]] may be found in the lamina propria, but these are strictly restricted to the neck region of the gallbladder.

#### 2. Fibromuscular Coat (Muscularis Externa)
Because there is no submucosa or muscularis mucosae, the lamina propria rests directly on the muscle layer.
*   **Muscle Arrangement:** This layer is a fibromuscular coat consisting of randomly placed bundles of [[smooth muscle]] cells intermixed with dense collagen and elastic fibers. 
*   **Lack of Organization:** Unlike the distinct inner circular and outer longitudinal layers seen in the rest of the gastrointestinal tract, the muscle bundles here run loosely in longitudinal, circular, and oblique directions.
*   **Rokitansky-Aschoff sinuses:** These are deep mucosal invaginations or diverticula that extend down into or occasionally through the fibromuscular coat. While they may resemble true glands in a 2D cross-section, they are simply deep extensions of the surface mucosa.

#### 3. Serosa and Adventitia
The outermost covering of the gallbladder depends on its anatomical position relative to the liver:
*   **Adventitia:** The superior surface of the gallbladder, which is firmly attached to the gallbladder fossa of the liver, is covered by a thick layer of dense connective tissue (adventitia) housing blood vessels, autonomic nerves, and lymphatics.
*   **Serosa:** The unattached inferior surface, which faces the peritoneal cavity, is covered by visceral [[peritoneum]] consisting of a mesothelium (simple squamous epithelium) over loose connective tissue.

### Key Microscopic Features (Spotter Guide)

To differentiate the gallbladder from the small intestine or other hollow viscera under a microscope, look for the following:

| Feature | Gallbladder | Small Intestine |
| :--- | :--- | :--- |
| **[[Villi]]** | Absent (Has temporary mucosal folds/rugae) | Present (Permanent structures) |
| **Goblet cells** | Absent | Present and numerous |
| **Muscularis mucosae** | Absent | Present |
| **Submucosa**| Absent | Present |
| **Muscularis Externa** | Loosely arranged, random bundles | Distinct inner circular and outer longitudinal layers |

*Mnemonic for Gallbladder Identification:*
**"No Sub, No Gob, No Muscularis Mucosae"** 
*(The gallbladder lacks a Submucosa, Goblet cells, and Muscularis mucosae)*.

### Clinical Anatomy
*   **Cholecystitis:** Inflammation of the gallbladder. In severe cases, the mucosa can become ulcerated with areas of necrosis.
*   **[[Cholelithiasis]] (Gallstones):** The formation or presence of stones within the gallbladder. The concentration of bile makes the gallbladder highly susceptible to stone formation. Stones can obstruct the [[cystic duct]] or lodge in the hepatopancreatic ampulla, producing severe pain and obstructive [[jaundice]].
*   **Pathology of Rokitansky-Aschoff sinuses:** These deep mucosal invaginations can harbor bacteria or minute gallstones, contributing to chronic cholecystitis and increasing the risk of intramural inflammation.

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
