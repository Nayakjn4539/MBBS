---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 230
---

# Development of Extra-Hepatic Biliary Apparatus

### Origin and Developmental Primordia

The [[extrahepatic biliary apparatus]] develops during the 4th week of intrauterine life. It originates from the hepatic bud (also known as the hepatic diverticulum), which is an endodermal outgrowth arising from the ventral wall of the terminal part of the foregut (future second part of the [[duodenum]]).

As the hepatic bud proliferates and grows ventrally and cranially into the septum transversum, it divides into two major subdivisions:

1. **Pars hepatica**: The larger, cranial portion.
2. **Pars cystica**: A smaller bud arising on the right side of the main outgrowth.

> [!warning] Diagram Alert
> flowchart showing the division of the hepatic bud into pars hepatica and pars cystica, and their subsequent respective derivatives

### Derivatives of the Hepatic Bud

The components of the extrahepatic biliary apparatus are directly derived from the subdivisions of the hepatic bud as follows:

| Embryological Structure                            | Adult Derivative                                                         |
| :------------------------------------------------- | :----------------------------------------------------------------------- |
| **Pars cystica**                               | Gallbladder and [[Cystic duct]]                                      |
| **Pars hepatica (undivided distal part)**      | Common hepatic duct                                                  |
| **Pars hepatica (right and left branches)**    | Right hepatic duct and Left hepatic duct                         |
| **Proximal narrow portion of the hepatic bud** | Common bile duct (extends between pars cystica and duodenum) |

_Mnemonic:_
To remember the division of the hepatic bud: **"H for Huge, C for Container"**

- **H**epatica gives the **H**uge liver and main hepatic ducts.
- **C**ystica gives the **C**ontainer (gallbladder) and its **C**onnector (cystic duct).

### Positional Changes During Development

Initially, the common bile duct opens onto the ventral aspect of the developing duodenum.

- As the stomach rotates, the duodenum takes on its characteristic C-shape and undergoes differential mural growth.
- This shifts the attachment of the common bile duct dorsomedially.
- Consequently, the common bile duct comes to lie adjacent to the ventral pancreatic bud, eventually opening together at the major duodenal papilla.

### Histogenesis of the Biliary Tissues

The tissues forming the walls of the extrahepatic biliary apparatus arise from two distinct embryological layers:

- **Epithelial lining:** Derived entirely from the endoderm of the hepatic bud.
- **Connective tissue and smooth muscle:** Derived from the splanchnic mesoderm (splanchnopleuric intraembryonic mesoderm) surrounding the foregut.
- **Serosa/Peritoneal covering:** Derived from the mesoderm of the septum transversum.

---

### Congenital Anomalies of the Extrahepatic Biliary Apparatus

Developmental errors during the formation, canalization, or migration of the hepatic bud lead to several clinically significant variations.

#### Anomalies of the Gallbladder

- **Anomalies of Shape:**
  - **Phrygian cap**: The fundus of the gallbladder is folded upon itself, resembling a cap.
  - **Hartmann’s pouch**: An abnormal downward out-pouching of the infundibulum (neck region) where gallstones frequently lodge.
- **Anomalies of Position:**
  - **Intrahepatic gallbladder**: The organ fails to emerge fully and remains embedded within the liver substance.
  - **Floating gallbladder**: The gallbladder is completely covered by peritoneum and suspended by a distinct mesentery. It is highly prone to torsion (volvulus) and subsequent ischemia.
  - **Left-sided / Transverse position**: Located under the left lobe of the liver or lying transversely.
- **Anomalies of Number:**
  - **Agenesis of gallbladder**: Complete failure of the pars cystica to develop.
  - **Duplication**: Formation of a bilobed gallbladder or complete duplication (often with two cystic ducts).
- **Anomalies of Attachment:**
  - **Sessile gallbladder**: The cystic duct is absent, and the gallbladder opens directly into the common bile duct.

#### Anomalies of the Extrahepatic Ducts

- **[[Extrahepatic biliary atresia]]**: A severe congenital condition where parts (or the entirety) of the extrahepatic ductal system fail to recanalize or degenerate. It presents as severe obstructive jaundice in neonates and requires urgent surgical intervention (e.g., Kasai procedure or liver transplant).
- **Abnormal Termination of Cystic Duct**:
  - It may join the common hepatic duct unusually low, joining near the [[ampulla of Vater]].
  - It may spiral anteriorly or posteriorly around the common hepatic duct before joining it on the left side.
  - It may drain anomalously into the right hepatic duct.
- **Accessory biliary ducts**: Aberrant ducts (e.g., Duct of Luschka) that drain directly from the right lobe of the liver into the gallbladder or extrahepatic ducts. These pose a high risk for postoperative bile leaks following a cholecystectomy.
- **Duplication / Choledochal Cysts**: Rare cystic dilatations or duplications of the common bile duct causing localized weakness and biliary stasis.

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
