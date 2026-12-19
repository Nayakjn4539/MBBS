---
status: pending
tags: []
subject: Anatomy
topic: Abdominal Organs
up: 647
---

# Cystic Duct

### Anatomical Overview
The cystic duct is a narrow, tubular structure of the extrahepatic biliary apparatus that connects the neck of the gallbladder to the common hepatic duct, merging to form the [[bile duct]] (common bile duct). 

*   **Dimensions:** It is typically 2 to 4 cm in length with a luminal diameter of 2 to 3 mm. 
*   **Course:** It begins at the neck of the gallbladder and runs downwards, backwards, and to the left. 
*   **Junction:** It usually joins the middle third of the combined length of the common hepatic and bile ducts. While it typically joins the right lateral aspect of the common hepatic duct at an acute angle, its exact mode of union is highly variable.

> [!warning] Diagram Alert
> course of the cystic duct and its union with the common hepatic duct to form the bile duct, showing the boundaries of Calot's triangle

### Internal Structure: Spiral Valve of Heister
The mucous membrane of the cystic duct forms a series of 5 to 12 crescentic folds that project into the lumen and are arranged in a spiral manner, collectively known as the **spiral valve of Heister**.
*   **Function:** Despite its name, it is not a true valve and does not regulate the flow of bile. Its primary function is to preserve the patency of the narrow, tortuous duct and prevent it from collapsing or kinking during sudden changes in intra-abdominal pressure.
*   These spiral folds are continuous with the obliquely ridged folds found in the neck of the gallbladder.

### Anatomical Relations
The cystic duct forms the crucial inferolateral boundary of the cystohepatic triangle, commonly known as **Calot's triangle**. This is a major anatomical landmark utilized by surgeons during cholecystectomy (gallbladder removal).

*   **Boundaries of Calot's Triangle:**
    *   *Inferolateral (Right):* Cystic duct
    *   *Medial (Left):* Common hepatic duct
    *   *Superior:* Inferior surface of the right lobe of the liver
*   **Contents:** The cystic artery typically traverses this triangle, passing superior to the cystic duct before dividing into superficial and deep branches to supply the gallbladder. It also contains the cystic lymph node (Node of Lund) and autonomic nerve fibers.

### Blood Supply and Innervation
*   **Arterial Supply:** Branches from the cystic artery. The cystic artery usually arises from the right hepatic artery within Calot's triangle.
*   **Venous Drainage:** Small cystic veins drain directly into the liver sinusoids or the right branch of the hepatic portal vein.
*   **Innervation:** The cystic plexus of nerves supplies the duct. This plexus is derived from the hepatic plexus and receives parasympathetic fibers from the vagus nerves, sympathetic fibers from the celiac plexus, and sensory fibers from the right phrenic nerve. 

### Embryological Development
*   The cystic duct and the gallbladder develop from the **pars cystica**, which is a small secondary bud arising from the right side of the primary endodermal hepatic bud.
*   The hepatic bud itself originates from the endoderm of the caudal part of the foregut during the 4th week of intrauterine life.

### Anatomical Variations
Anatomical variations of the cystic duct are present in a significant portion of the population and are of paramount importance during biliary surgeries to prevent accidental ligation or transection of the main bile ducts.

| Type of Variation | Description | Clinical Implication |
| :--- | :--- | :--- |
| **Abnormal Length** | The duct can be extremely short or exceptionally long. | A very short cystic duct makes surgical ligation hazardous, increasing the risk of accidentally tying off the common hepatic or bile duct. |
| **Low Insertion** | Joins the common hepatic duct very low, close to the duodenum. | Can complicate the dissection of the bile duct during surgery. |
| **Parallel Course** | Runs parallel to the common hepatic duct in a shared connective tissue sheath for a variable distance before fusing. | Surgeons must carefully separate the two ducts before clamping the cystic duct. |
| **Anterior/Posterior Spiral** | Spirals around the anterior or posterior aspect of the common hepatic duct to join its left medial side. | Alters the standard anatomical landmarks, making identification challenging. |
| **Anomalous Union** | May drain directly into the right hepatic duct or, very rarely, into the stomach. | High risk of iatrogenic injury to the right hepatic duct if unrecognized. |

### Clinical Anatomy
*   **Cholelithiasis and Biliary Colic:** Small gallstones can easily pass from the gallbladder and lodge in the narrow cystic duct or near the sphincter of the hepatopancreatic ampulla. Impaction in the cystic duct prevents the gallbladder from emptying, and intense smooth muscle contractions against the obstruction produce severe, spasmodic pain known as biliary colic.
*   **Cholecystitis:** Obstruction of the cystic duct leads to bile stasis, which often progresses to chemical and secondary bacterial inflammation of the gallbladder (acute cholecystitis). Pain from this inflammation can be referred to the epigastrium, right shoulder, or inferior angle of the right scapula. 

### Mnemonic
To easily remember the formation of the biliary tree and the letters involved:
**C**ats **C**atch **B**irds
**C**ystic duct + **C**ommon hepatic duct = **B**ile duct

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
