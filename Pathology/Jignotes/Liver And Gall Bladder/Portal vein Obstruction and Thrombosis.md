---
status: pending
tags: []
subject: Pathology
topic: Liver And Gall Bladder
up: 649
---

### Portal Vein Obstruction and [[Thrombosis]]

**Definition and Overview**
Portal vein obstruction and portal vein thrombosis refer to the blockage of the portal vein, leading to reduced portal blood flow to the liver and acting as a primary cause of prehepatic [[portal hypertension]].

**Etiology and Pathogenesis**
The etiology of portal vein obstruction is diverse and can be categorized into prehepatic, hepatic, and systemic causes.

*   **Thrombophilia and Hypercoagulable States:** Unexplained intra-abdominal thrombosis in the portal veins should prompt investigation for underlying prothrombotic conditions, notably myeloproliferative neoplasms (associated with the JAK2 mutation) and [[paroxysmal nocturnal hemoglobinuria]] (assessed via flow cytometry for CD55/CD59/FLAER).
*   **Hepatic Diseases:** Hepatic cirrhosis is a major contributor to portal venous thrombosis.
*   **Neoplastic Obstruction:** Intravenous invasion by primary carcinoma of the liver (such as [[hepatocellular carcinoma]]) can directly obstruct the portal vein.
*   **Infectious Causes (Portal Pyaemia):** Spread of pelvic or gastrointestinal infections (e.g., appendicitis, diverticulitis, and empyema of gallbladder) can result in portal pylephlebitis and septic emboli reaching the portal system.
*   **Parasitic Infections:** In [[schistosomiasis]], schistosome eggs get diverted to the portal collaterals, and the resulting fibrosis obliterates the portal veins.
*   **Congenital/Structural:** [[Myelofibrosis]] and the congenital absence of the portal vein can also manifest as prehepatic portal hypertension.

*Mnemonic for Causes of Portal Vein Thrombosis: **"PANTS"***
*   **P**ylephlebitis (from abdominal infections like appendicitis)
*   **A**nomalies (congenital absence of the portal vein)
*   **N**eoplasms (intravenous invasion by hepatocellular carcinoma)
*   **T**hrombophilia (myeloproliferative neoplasms, paroxysmal nocturnal hemoglobinuria)
*   **S**chistosomiasis and Sclerosis (hepatic cirrhosis)

**Morphologic Features and Hepatic Pathology**
True ischemic infarcts of the liver are uncommon due to the dual blood supply from the hepatic artery and portal vein. However, obstruction of the portal vein leads to distinct morphological changes:

*   **Infarct of Zahn**: This is a non-ischaemic infarct that occurs due to reduced portal blood flow over a long duration.
*   **Macroscopic Appearance**: Produces a sharply defined red-blue area within the liver parenchyma.
*   **Microscopic Appearance**: Characterized by the chronic atrophy of [[Bilirubin Metabolism|hepatocytes]] and marked dilatation of the hepatic sinusoids.

**Clinical Features and Consequences**
The primary consequence of portal vein obstruction is the development of portal hypertension, which leads to the opening of [[portosystemic shunts]] to bypass the blocked portal circulation.

*   **[[Esophageal Varices]]**: Increased blood flow into veins at the gastroesophageal junction; rupture of these varices can lead to massive, potentially fatal upper gastrointestinal hemorrhage.
*   **Caput Medusae**: Dilatation of the periumbilical veins of the abdominal wall.
*   **[[Hemorrhoids]]**: Shunting of blood into the venous plexuses of the rectum.
*   **[[Congestive Splenomegaly]]**: Pooling of blood in the spleen due to venous backpressure.
*   **[[Ascites]]**: Accumulation of fluid in the peritoneal cavity resulting from increased hydrostatic pressure in the portal system.

> [!warning] Diagram Alert
> Flowchart depicting the etiology of portal vein thrombosis leading to portal hypertension and the subsequent development of portosystemic shunts, ascites, and splenomegaly

**Major Clinical Consequences of Portal Vein Obstruction**

| Pathophysiological Mechanism | Clinical Consequence | Presentation / Complication |
| :--- | :--- | :--- |
| Opening of portosystemic shunts | Esophageal varices | Massive upper gastrointestinal hemorrhage |
| Opening of portosystemic shunts | Caput medusae | Prominent periumbilical abdominal veins |
| Opening of portosystemic shunts | Hemorrhoids | Rectal bleeding |
| Venous backpressure | Congestive splenomegaly | Splenic enlargement, possible hypersplenism |
| Increased hydrostatic pressure | Ascites | Accumulation of fluid in the peritoneal cavity |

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
