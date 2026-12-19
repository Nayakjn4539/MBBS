---
status: pending
tags: []
subject: Pathology
topic: Liver And Gall Bladder
up: 630
---

# Portosystemic Shunts

**Definition and Pathogenesis**
Portosystemic shunts are collateral vascular channels that open to divert blood from the portal venous system directly into the systemic circulation. They develop primarily as a compensatory response to [[portal hypertension]], which is most frequently caused by [[Primary Biliary Cirrhosis|liver cirrhosis]]. When the normal flow of blood through the liver is obstructed, the increased hydrostatic pressure forces the blood to seek alternative pathways (collaterals) where the portal and systemic venous systems communicate.

> [!warning] Diagram Alert
> Pathogenesis and sites of portosystemic shunts in liver cirrhosis

**Major Sites of Portosystemic Anastomoses**
There are three principal sites where these collateral channels become engorged and clinically significant, leading to distinct physical presentations:

| Location of Anastomosis | Dilated Vessels (Clinical Finding) | Clinical Consequence / Presentation |
| :--- | :--- | :--- |
| **Gastroesophageal junction** | [[Esophageal varices]] | Most clinically significant; rupture can cause massive, life-threatening upper gastrointestinal hemorrhage presenting as haematemesis and melena. |
| **Rectum** | [[Hemorrhoids]] | Dilation of the rectal veins (portal communicating with systemic) that can lead to local discomfort and lower GI bleeding. |
| **Periumbilical abdominal wall** | Caput medusae | Prominent collateral vessels radiating from the umbilicus resembling the head of Medusa. |

*Mnemonic for Portosystemic Shunt Sites:*
**"Gut, Butt, and Caput"**
*   **Gut:** Esophageal varices (Gastroesophageal junction)
*   **Butt:** Hemorrhoids (Rectum)
*   **Caput:** Caput medusae (Periumbilical veins)

**Associated Clinical Features and Complications**
Apart from the direct formation of these vascular channels, the diversion of portal blood away from the liver leads to several systemic consequences:
*   **Variceal Bleeding:** Rupture of esophageal varices is a medical emergency and the most important complication, potentially causing fatal [[haemorrhage]].
*   **Hepatic encephalopathy:** Because blood bypasses the liver, toxic metabolic byproducts (such as ammonia) are not detoxified by [[Bilirubin Metabolism|hepatocytes]] and eventually reach the brain, leading to mental status changes.
*   **Fetor hepaticus:** A musty, sweet odor of the breath. It results from the portosystemic shunting of blood, which allows mercaptans (formed by the action of gastrointestinal bacteria on methionine) to pass directly to the lungs without being metabolized by the liver.
*   **[[Congestive splenomegaly]]:** The backpressure in the splenic vein results in massive enlargement of the spleen, which can further lead to [[Spleenomegaly and Hypersplenism#Hypersplenism|hypersplenism]] (manifesting clinically as [[Drug Induced Thrombocytopenia|thrombocytopenia]] and [[leukopenia]]).
*   **[[Ascites]]:** Accumulation of fluid in the peritoneal cavity invariably accompanies these shunts due to the underlying portal hypertension.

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
