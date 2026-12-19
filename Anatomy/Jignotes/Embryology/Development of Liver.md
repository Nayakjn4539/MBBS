---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 229
---

# Development of Liver

The [[liver]] is the largest gland in the human body, and its development begins during the 4th week of intrauterine life. It develops from two distinct embryological primordia: the endodermal hepatic bud and the mesodermal septum transversum. 

#### 1. Embryological Primordia and Initial Growth
*   The hepatic bud arises as an endodermal outgrowth from the ventral margin of the terminal part of the foregut (which ultimately forms the upper half of the second part of the [[duodenum]]).
*   The cells of this rapidly proliferating bud grow ventrally and cranially into the ventral mesogastrium and penetrate the septum transversum (the unsplit mass of [[intraembryonic mesoderm]] located between the [[pericardial cavity]] and the [[yolk sac]]).

#### 2. Subdivisions of the Hepatic Bud
As the hepatic bud elongates, it divides into two distinct parts:
*   **Pars hepatica (Large cranial part):** Forms the liver parenchyma and the [[hepatic ducts]].
*   **Pars cystica (Small caudal part):** Forms the gallbladder and the [[cystic duct]].

> [!warning] Diagram Alert
> flowchart showing the development of the liver from the hepatic bud and septum transversum

#### 3. Formation of Hepatic Architecture (Histogenesis)
The intricate architecture of the liver is established by the interaction between the endodermal cells of the pars hepatica and the mesenchyme of the septum transversum.

*   **Epithelial Components:** The pars hepatica divides into right and left branches, which become the right and left hepatic ducts and form the respective right and left lobes of the liver. The terminal cells of these branches form interlacing columns known as hepatic trabeculae. These trabeculae differentiate into the hepatocytes and the epithelial lining of the intrahepatic biliary passages.
*   **Vascular Components:** Simultaneously, the vitelline veins and umbilical veins that run through the septum transversum break up and form a vast network of hepatic sinusoids, which establish communication with the hepatic trabeculae.
*   **Mesenchymal Components:** The septum transversum contributes the essential mesodermal derivatives of the liver, including the fibrous capsule of Glisson, connective tissue cells, [[Kupffer cells]] (hepatic macrophages), and hematopoietic cells.

#### 4. Embryological Derivatives of the Liver

| Adult Liver Component | Embryological Origin |
| :--- | :--- |
| Hepatocytes | Endoderm of the hepatic bud (Pars hepatica) |
| Intrahepatic biliary apparatus | Endoderm of the hepatic bud (Pars hepatica) |
| Kupffer cells | Mesoderm of the septum transversum |
| Hematopoietic cells | Mesoderm of the septum transversum |
| Connective tissue stroma & Capsule | Mesoderm of the septum transversum |
| Hepatic sinusoids | Vitelline veins and umbilical veins invading the septum transversum |

> **Mnemonic to remember Septum transversum derivatives in the liver:**
> **"C H S K" (Cheese Kake)**
> **C**onnective tissue / Capsule
> **H**ematopoietic cells
> **S**inusoids (endothelium from invading veins)
> **K**upffer cells

#### 5. Molecular Regulation of Liver Development
*   The initial induction of the hepatic diverticulum is orchestrated by fibroblast growth factor 2 (FGF2), which is secreted by the cardiac mesoderm.
*   Bone morphogenetic proteins (BMPs) secreted by the septum transversum enhance the competence of the foregut endoderm to respond to FGF2 signals.
*   Hepatocyte nuclear transcription factors (HNF3 and HNF4) regulate the specific differentiation of the endoderm into hepatocytes and biliary cell lineages.

#### 6. Functions and Growth of the Fetal Liver
*   **Hematopoiesis:** The fetal liver acts as a major hematopoietic organ. Blood cell formation begins in the 6th week of intrauterine life and continues until birth.
*   **Bile Secretion:** The newly formed hepatocytes begin secreting bile around the 12th week of intrauterine life. 
*   **Massive Growth:** The rapid and massive growth of the fetal liver (which can occupy most of the upper abdomen by the 3rd month) is driven by the highly oxygenated blood supply it receives from the left umbilical vein and ductus venosus, along with its active, proliferating hematopoietic tissue.

#### 7. Formation of Associated Peritoneal Folds
As the developing liver expands massively into the septum transversum, the mesoderm stretches and thins out to form various peritoneal ligaments. The ventral mesogastrium forms the:
1.  [[Lesser omentum]] (between the liver and the foregut).
2.  [[Falciform ligament]] (between the liver and the ventral abdominal wall).
3.  Coronary ligaments and triangular ligaments.

#### 8. Developmental Anomalies of the Liver
Anomalies in liver development are relatively rare, but can manifest clinically:
*   **Riedel’s lobe:** A tongue-like downward extension of the right lobe of the liver.
*   **Polycystic liver:** Arises from a failure of union between the intrahepatic biliary canaliculi and the extrahepatic bile ducts, leading to cyst formation within the liver parenchyma.
*   **Intrahepatic biliary atresia:** A highly severe congenital anomaly characterized by the obliteration or absence of the intrahepatic bile ducts, typically requiring a liver transplantation for survival.
*   **Accessory liver:** Ectopic liver tissue that may be found within the falciform ligament.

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
