---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Blood Supply
up: 623
---

# Splenic Artery

The splenic artery is the largest branch of the [[Coeliac trunk]] and serves as the primary arterial supply to the spleen, along with providing significant collateral supply to the stomach and [[Pancreas]]. 

#### Key Characteristics
*   **Tortuosity:** It is famously known as one of the most tortuous (sinuous) arteries in the human body.
*   **Age-related changes:** The tortuosity of the vessel becomes more pronounced with advancing age.
*   **Type:** It acts as a major distributing artery for foregut derivatives. 

#### Course and Relations
The artery follows a highly characteristic and twisting path to reach its target organ:
1.  **Origin:** Arises from the anterior aspect of the abdominal aorta as one of the three terminal branches of the coeliac trunk (at the level of T12-L1).
2.  **Initial Course:** Runs horizontally to the left, passing posterior to the stomach and the lesser sac.
3.  **Pancreatic Relation:** Courses tightly along the superior border of the body and tail of the pancreas. It frequently forms multiple loops or coils that project just above the superior border of the gland.
4.  **Renal Relation:** Passes anterior to the left kidney and the left suprarenal gland.
5.  **Terminal Course:** Enters the Splenorenal ligament (lienorenal ligament), where it travels alongside the tail of the pancreas to finally reach the hilum of the spleen.

> [!warning] Diagram Alert
> course and branches of the splenic artery from the coeliac trunk to the spleen

#### Branches and Distribution
The splenic artery gives off numerous branches as it travels toward the spleen, which can be grouped functionally:

| Branch Name | Area of Distribution / Details |
| :--- | :--- |
| **Pancreatic branches** | Numerous branches supplying the body and tail of the pancreas (e.g., dorsal pancreatic, great pancreatic artery, and artery to the tail of the pancreas). |
| **Short gastric arteries** | 5 to 7 small branches that ascend through the gastrosplenic ligament to supply the fundus of the stomach. |
| **Left gastroepiploic (gastro-omental) artery** | Runs along the greater curvature of the stomach, supplying both the stomach wall and the greater omentum. |
| **Terminal Splenic branches** | 5 to 7 segmental branches that enter the splenic hilum. Within the spleen, these repeatedly divide to form straight vessels called *penicilli*, which further branch into ellipsoids and arterial capillaries. |
| **Variant branches** | Occasionally gives rise to a posterior gastric artery or small retroperitoneal branches. |

**Mnemonic to remember the branches of the Splenic Artery:**
**S**ome **P**eople **L**ike **S**ausages
*   **S**plenic terminal branches
*   **P**ancreatic branches
*   **L**eft gastroepiploic artery
*   **S**hort gastric arteries

#### Clinical Anatomy and Applied Aspects
*   **Splenectomy Precautions:** During surgical removal of the spleen (splenectomy), the splenic vessels must be carefully ligated within the splenorenal ligament. Because the tail of the pancreas lies in immediate proximity to the splenic artery at the hilum, extreme care must be taken to avoid damaging the pancreatic tissue, which is rich in islets of Langerhans.
*   **Partial Splenectomy:** Because the terminal splenic branches supply specific vascular segments of the spleen without major intersegmental anastomoses, individual segmental arteries can be ligated close to the organ. This devascularizes a specific region (which turns dark blue), allowing for wedge resection while preserving the rest of the functional splenic tissue.
*   **Splenic Artery Aneurysms:** The splenic artery is a common site for intra-abdominal aneurysms. These can be diagnosed via arteriography and treated using selective embolization or the insertion of an arterial stent. 
*   **Collateral Circulation:** The left gastroepiploic and short gastric arteries provide vital collateral circulation to the stomach and can help maintain viability if other major gastric vessels are compromised.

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
