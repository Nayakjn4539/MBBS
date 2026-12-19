---
status: pending
tags: []
subject: Surgery
topic: Abdomen-Stomach And Duodenum
up: 301
---

# Surgical Anatomy of Stomach

The stomach acts as a ‘J-shaped’ reservoir for ingested food, where mechanical breakdown and initial digestion occur before contents pass into the [[Parts of GI System|duodenum]].

> [!warning] Diagram Alert
> Drawing of the stomach showing anatomical regions (Fundus, Body, Antrum, Pylorus) and the arterial blood supply

### Anatomical Regions
The stomach is divided into four distinct anatomic regions,:
*   **Cardia:** The region immediately surrounding the oesophagogastric junction.
*   **Fundus:** The dome-shaped upper curvature located superior to the cardia.
*   **Body:** The main central region of the stomach.
*   **Pyloric part:** The distal region, further subdivided into the **pyloric antrum** and the **pyloric canal**. The pylorus acts as a sphincter controlling outflow.

**Endoscopic Anatomy:**
*   **Z-line:** Represents the **squamocolumnar junction** (the transition from oesophageal squamous epithelium to gastric columnar epithelium).

### Arterial Blood Supply
The stomach has a rich blood supply derived entirely from the **coeliac trunk**. The vessels form anastomotic arcades along the curvatures.

| Location | Artery | Origin |
| :--- | :--- | :--- |
| **Lesser Curvature** | **Left gastric artery** | Direct branch of Coeliac trunk |
| | **Right gastric artery** | Branch of Hepatic artery |
| **Greater Curvature** | **Left gastroepiploic artery** | Branch of Splenic artery |
| | **Right gastroepiploic artery** | Branch of Gastroduodenal artery |
| **Fundus** | **Short gastric arteries** | Branch of Splenic artery |

### Venous Drainage
The veins generally accompany the arteries and drain into the **portal venous system**.
*   **Lesser Curve:** Drains into the **portal vein**. The **coronary vein** (left gastric vein) runs along the lesser curve towards the oesophagus and is a critical site for portosystemic anastomosis; it becomes markedly dilated in **[[portal hypertension]]**, leading to **[[Oesophageal Ulcers and Varicosities#Oesophageal Varices|oesophageal varices]]**.
*   **Greater Curve:** Drains into the **splenic vein**.

### Nerve Supply
The stomach possesses both intrinsic and extrinsic nerve supplies.

**1. Intrinsic Supply:**
*   **Myenteric plexus of Auerbach**: Located between the muscle layers. Ganglia are well developed in the **antrum**.
*   **Submucosal plexus of Meissner**: Located in the submucosa; contains relatively fewer ganglionic cells compared to the rest of the gut.

**2. Extrinsic Supply (Vagus Nerve - CN X):**
The vagus nerves provide parasympathetic supply (secretory and motor function). They enter the abdomen through the **oesophageal hiatus** as anterior and posterior trunks.

*   **Anterior Vagus Nerve** (Left Vagus):
    *   Gives off **hepatic branches**.
    *   Continues as the **Anterior Nerve of Latarjet** along the lesser curvature.
    *   Terminates as the **"Crow’s foot"** to supply the **pyloric antrum**.
*   **Posterior Vagus Nerve** (Right Vagus):
    *   Gives off **coeliac branches**.
    *   Gives off the **"Criminal nerve of Grassi"**: The first branch of the posterior vagus, supplying the fundus. *Failure to divide this nerve during vagotomy is a common cause of recurrent ulceration*.
    *   Continues as the **Posterior Nerve of Latarjet**.

> [!warning] Diagram Alert
> Diagram of the vagus nerve supply to the stomach, highlighting the Anterior and Posterior Latarjet nerves and the Crow's foot

**Sympathetic Supply:** Derived mainly from the **coeliac ganglia**.

### Lymphatic Drainage
Understanding lymphatic drainage is the key to radical surgery for **[[gastric cancer]]**. The lymphatics generally follow the arterial supply.

**General Pattern:**
*   **Antrum:** Drains to **right gastric lymph nodes** (superiorly) and **right gastroepiploic nodes** / **subpyloric nodes** (inferiorly).
*   **Pylorus:** Drains to **suprapyloric nodes** and **subpyloric nodes** (situated around the **gastroduodenal artery**).
*   **Efferent flow:** From these regional nodes, lymph drains to the **para-aortic nodes** around the **coeliac axis** and **superior mesenteric nodes**.

**Japanese Classification of Lymph Node Stations:**
For surgical clearance (lymphadenectomy), nodes are grouped into stations,:

| Station No. | Anatomical Location |
| :--- | :--- |
| **1** | Right paracardial nodes |
| **2** | Left paracardial nodes |
| **3** | Along the Lesser curvature |
| **4** | Along the Greater curvature |
| **5** | Suprapyloric nodes |
| **6** | Infrapyloric nodes |
| **7** | Along the Left gastric artery |
| **8** | Along the Common hepatic artery |
| **9** | Around the Coeliac axis |
| **10** | At the Splenic hilum |
| **11** | Along the Splenic artery |
| **12** | In the Hepatoduodenal ligament |

**Surgical Significance:**
*   **D1 Gastrectomy:** Removal of perigastric nodes (Stations 1–6).
*   **D2 Gastrectomy:** Removal of perigastric nodes plus nodes along major vessels (Stations 7–11/12). This is considered the standard for curative resection in many guidelines.
*   Adequate staging requires the removal and analysis of at least **15 lymph nodes**.

### Relations
*   **Anterior:** Liver, anterior abdominal wall, diaphragm.
*   **Posterior (Stomach Bed):** The stomach lies on the **stomach bed**, separated by the **lesser sac**. Structures include the **[[pancreas]]** (body and tail), **left kidney**, **left suprarenal gland**, **[[spleen]]**, and **transverse mesocolon**.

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
