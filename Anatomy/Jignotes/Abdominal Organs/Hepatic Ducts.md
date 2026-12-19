---
status: pending
tags: []
subject: Anatomy
topic: Abdominal Organs
up: 645
---

# Hepatic Ducts

### General Anatomy of the Hepatic Ducts
The right and left hepatic ducts are major components of the [[Extrahepatic biliary apparatus]], which is responsible for collecting bile from the liver and transmitting it to the second part of the duodenum. 

*   **Emergence:** The right and left hepatic ducts emerge from the right and left lobes of the liver at the Porta hepatis. 
*   **Formation of the Common Hepatic Duct:** Outside the liver, the right and left hepatic ducts unite to form the Common hepatic duct.
*   **Relations at the Porta Hepatis:** The structures at the porta hepatis are arranged in a specific anteroposterior order:
    1.  Hepatic ducts (Anterior)
    2.  Proper hepatic artery (Middle)
    3.  Branches of the portal vein (Posterior).

**Mnemonic to remember structures at the porta hepatis (from anterior to posterior):** 
**DAV** 
**D**ucts $\rightarrow$ **A**rtery $\rightarrow$ **V**ein

### Segmental and Sectoral Drainage (Intrahepatic Biliary Tree)
The formation of the major hepatic ducts within the liver parenchyma is highly organized based on the functional segments of the liver.

**Left Hepatic Duct**
*   Formed by the union of the bile ducts draining segments II and III.
*   This union typically occurs deep to or to the left of the umbilical part of the left branch of the hepatic portal vein.
*   The bile duct from segment IV typically drains directly into the left hepatic duct.

**Right Hepatic Duct**
*   Formed by the convergence of the right anterior (medial) sectoral duct and the right posterior (lateral) sectoral duct.
*   **Right anterior sectoral duct:** Drains segments V and VIII.
*   **Right posterior sectoral duct:** Drains segments VI and VII.
*   *Surgical Importance:* The right posterior sectoral duct usually curves around the posterior aspect of the right anterior duct before fusing with its medial aspect. This anatomical curve is known as Hjortsjö’s crook and must be carefully navigated during right-sided liver resections to prevent biliary injury.

**Caudate Lobe (Segment I)**
*   Drained by an average of three small ducts at the hilar plate.
*   The right-sided duct usually drains into the right hepatic duct (or posterior sectoral branch), while the left-sided duct frequently crosses over to drain into the right posterior sectoral duct.

> [!warning] Diagram Alert
> Flowchart of bile drainage from intrahepatic canaliculi to the common hepatic duct

### Anatomical Variations of Hepatic Ducts
The branching pattern of the intrahepatic ducts is highly variable. Familiarity with these variations is crucial for safe hepatobiliary surgery.

| Type | Approximate Incidence | Anatomical Description |
| :--- | :--- | :--- |
| **Type 1** | ~60% | Normal anatomy: Classic right and left hepatic ducts unite to form the common hepatic duct. |
| **Type 2** | 10–15% | Absence of a right hepatic duct. The common hepatic duct is formed by the simultaneous union of three ducts: the right anterior sectoral, right posterior sectoral, and left hepatic ducts (a "trifurcation" pattern). |
| **Type 3** | 10–15% | One of the right sectoral ducts (more commonly the posterior sectoral duct) drains anomalously into the left hepatic duct. |
| **Type 4** | Rare | Low drainage of the right posterior sectoral duct directly into the common hepatic duct. |

*   **Subvesical Duct (Duct of Luschka):** A rare, small accessory bile duct draining segment V that traverses the gallbladder fossa to join the right hepatic duct, anterior sectoral branch, or common hepatic duct. Injury to this duct during a cholecystectomy is a known cause of postoperative bile leaks.
*   **Hepatocystic Duct:** A rare variation where the common bile duct is absent, and both the right and left hepatic ducts drain directly into the gallbladder.

### Microscopic Anatomy (Histology)
Bile flows centripetally (opposite to the flow of blood) from the center of the hepatic lobules toward the portal triads at the periphery. The microscopic pathway of the hepatic duct system is as follows:
1.  **Bile canaliculi:** Receive bile directly from the hepatocytes.
2.  **Intralobular ductules (Canals of Hering):** Lined by simple cuboidal epithelium, these collect bile from the canaliculi.
3.  **Interlobular ducts:** Run through the interlobular connective tissue septa as part of the portal triad. They are lined by simple cuboidal to columnar epithelium.
4.  **Major Hepatic Ducts:** The interlobular ducts progressively join to form the larger right and left hepatic ducts.

### Embryological Development
*   The entire liver and biliary apparatus originate from the endodermal hepatic bud.
*   The hepatic bud divides into a larger cranial part (*pars hepatica*) and a smaller caudal part (*pars cystica*).
*   The *pars hepatica* divides into right and left branches, which differentiate into the right and left hepatic ducts. The terminations of these ducts subsequently grow into the mesenchyme of the septum transversum to form the parenchyma of the liver lobes.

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
