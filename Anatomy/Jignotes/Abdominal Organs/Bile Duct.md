---
status: pending
tags: []
subject: Anatomy
topic: Abdominal Organs
up: 648
---

# Bile Duct

### Bile Duct (Common Bile Duct)

The bile duct is an essential component of the extrahepatic biliary apparatus that serves as a conduit to convey bile from the liver and gallbladder into the gastrointestinal tract for digestion. 

**Formation and Dimensions**
*   **Formation:** It is formed near the porta hepatis by the union of the cystic duct and the Common hepatic duct at an acute angle.
*   **Length:** Approximately 8 cm.
*   **Diameter:** Normally around 6 mm (increases slightly with advancing age, up to 7 mm on ultrasound).

> [!warning] Diagram Alert
> parts and relations of the bile duct and its opening into the duodenum

### Course and Parts of the Bile Duct
The bile duct passes downwards and backwards. Based on its anatomical relationship with the duodenum and pancreas, it is divided into four distinct parts:

| Part | Location | Key Relations |
| :--- | :--- | :--- |
| **1. Supraduodenal Part** | Runs in the right free margin of the lesser omentum. | **Anteriorly:** Liver <br> **Posteriorly:** Portal vein, epiploic foramen (of Winslow) <br> **To the left:** Hepatic artery |
| **2. Retroduodenal Part** | Lies posterior to the first part of the duodenum. | **Anteriorly:** First part of the duodenum <br> **Posteriorly:** Inferior vena cava (IVC) <br> **To the left:** Gastroduodenal artery |
| **3. Infraduodenal (Pancreatic) Part** | Embedded in, or lying in a groove on, the posterior surface of the head of the pancreas. | **Anteriorly:** Head of the pancreas <br> **Posteriorly:** Inferior vena cava and right renal vein |
| **4. Intraduodenal Part** | Passes obliquely through the medial wall of the second part of the duodenum. | Unites with the main pancreatic duct to form the Hepatopancreatic ampulla (of Vater). Opens at the summit of the Major duodenal papilla (8 to 10 cm distal to the pylorus). |

### Sphincters of the Terminal Bile Duct
The distal segment of the biliary apparatus is heavily guarded by smooth muscle sphincters that regulate bile flow and prevent duodenal reflux:
1.  **Sphincter choledochus (Sphincter of Boyden):** A ring of smooth muscle surrounding the terminal bile duct just above its junction with the pancreatic duct. It normally stays closed to allow bile to back up and concentrate in the gallbladder. It relaxes in response to fatty meals (mediated by the hormone cholecystokinin or CCK).
2.  **Sphincter pancreaticus:** Surrounds the terminal part of the pancreatic duct.
3.  **[[Sphincter of Oddi]] (Sphincter ampullae):** A complex sphincter that surrounds the hepatopancreatic ampulla itself.

### Blood Supply, Venous Drainage, and Nerve Supply
*   **Arterial Supply:** The bile duct receives its blood supply segmentally:
    *   *Upper part:* Supplied by the cystic artery.
    *   *Middle part:* Supplied by the right hepatic artery.
    *   *Lower part:* Supplied by the posterior superior pancreaticoduodenal artery (a branch of the gastroduodenal artery).
*   **Venous Drainage:** Small veins from the bile duct drain directly into the portal vein or enter the liver.
*   **Nerve Supply:** Derived from the cystic plexus (via the hepatic plexus, coeliac plexus, vagi, and right phrenic nerve) and the nerve plexus over the superior pancreaticoduodenal artery. 

### Histology
*   **Mucosal Layer:** Composed of a tall columnar epithelium continuous with the hepatic ducts, gallbladder, and duodenum. The mucosa features numerous tubulo-alveolar (or tubulo-acinar) mucosal glands that secrete mucus.
*   **Outer Fibromuscular Layer:** Consists of fibrous connective tissue intermixed with scattered longitudinal, oblique, and circular smooth muscle cells.

### Embryological Development
The bile duct develops from the narrow, elongated portion of the endodermal **hepatic bud**, located specifically between the *pars cystica* (which forms the gallbladder and cystic duct) and the duodenal part of the foregut. Initially, the duct opens on the ventral aspect of the developing duodenum. Due to differential wall growth and the normal rotation of the midgut and duodenal loop, its opening migrates to the dorsomedial aspect.

### Clinical Anatomy
*   **Biliary Obstruction (Jaundice):** Gallstones migrating from the gallbladder can become impacted in the bile duct, particularly at the narrow sphincter of the ampulla. This blocks bile flow, causing obstructive jaundice and severe colicky pain.
*   **Carcinoma of the Head of Pancreas:** Because the infraduodenal (pancreatic) segment of the bile duct is embedded in the head of the pancreas, tumors in this region easily compress the duct, presenting clinically with painless, progressive obstructive jaundice.
*   **Double Duct Sign:** Seen in imaging (like ERCP or MRCP) where both the bile duct and the main pancreatic duct are dilated proximal to an obstructing lesion (such as a periampullary carcinoma).

> **Mnemonic for the Parts of the Bile Duct:**
> **S**ome **R**eally **P**owerful **I**ntestines
> *   **S**upraduodenal
> *   **R**etroduodenal
> *   **P**ancreatic (Infraduodenal)
> *   **I**ntraduodenal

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
