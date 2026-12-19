---
status: pending
tags: []
subject: Surgery
topic: Abdomen-Rectum And Anus
up: 398
---
# Anal Sphincterotomy

Anal Sphincterotomy, specifically **Lateral Internal Sphincterotomy (LIS)**, is the surgical "gold standard" procedure for the treatment of Chronic Anal Fissure. The primary goal is to reduce the resting pressure of the Internal Anal Sphincter (IAS), thereby improving blood flow to the Anoderm and allowing the fissure to heal.

## Rationale and Pathophysiology
*   **Pathophysiology of Fissure:** A tear in the anal canal causes severe pain, triggering **spasm** and **hypertonia** of the Internal Anal Sphincter. This high pressure reduces mucosal blood flow (ischemia), preventing healing and creating a vicious cycle.
*   **Surgical Mechanism:** Dividing a portion of the distal internal sphincter breaks this cycle by permanently relaxing the muscle, relieving spasm, and restoring perfusion to the fissure site.

> [!warning] Diagram Alert
> diagram showing the cross-section of the anal canal, highlighting the internal and external sphincters, the dentate line, and the line of incision for lateral internal sphincterotomy

## Indications
*   Chronic Anal Fissure refractory to conservative management (e.g., fiber, sitz baths) and pharmacological therapy (e.g., Nitroglycerin ointment, Diltiazem, Botulinum Toxin Injection).
*   Severe, persistent pain during and after defecation (often described as "passing broken glass").
*   High resting anal pressure confirmed by Anal Manometry (though rarely strictly required for diagnosis).

## Contraindications
*   **Existing Fecal Incontinence:** Cutting the sphincter will worsen this.
*   **Obstetric Trauma:** Women with previous Sphincter Injuries during childbirth.
*   **Elderly Patients:** Higher risk of incontinence due to naturally weaker muscles.
*   **Active Infection:** Such as Perianal Abscess or [[Proctitis]].
*   **Crohn's Disease:** High risk of non-healing wounds and incontinence.

## Surgical Techniques
The procedure focuses on the **Internal Anal Sphincter** only. The External Anal Sphincter must be preserved to maintain voluntary continence. The incision is typically made at the **3 o'clock** or **9 o'clock** positions (lateral aspect) to avoid the anterior/posterior midline where fissures usually occur.

### 1. Closed Lateral Internal Sphincterotomy
This is a "blind" or tactile technique.
*   **Anesthesia:** Local Anaesthesia, Regional Anaesthesia, or General Anaesthesia.
*   **Position:** Lithotomy Position or Prone Jack-knife Position.
*   **Technique:**
    1.  A bivalve speculum is inserted to identify the Intersphincteric Groove (the depression between the internal and external sphincters).
    2.  A narrow scalpel (e.g., Cataract knife or No. 11 blade) is inserted through the perianal skin into the intersphincteric plane.
    3.  The blade is advanced carefully parallel to the internal sphincter.
    4.  The blade is rotated 90 degrees towards the internal sphincter.
    5.  The muscle is divided by cutting against the index finger inserted in the anal canal (for support, not to be cut!).
    6.  The defect is felt as a "gap" in the muscle.
    7.  Hemostasis is secured with pressure.

### 2. Open Lateral Internal Sphincterotomy
This technique allows direct visualization of the muscle fibers.
*   **Incision:** A radial or circumferential incision is made in the skin over the intersphincteric groove.
*   **Dissection:** The anoderm is dissected from the underlying Internal Sphincter. The plane between the internal and external sphincter is developed.
*   **Division:** The distal portion of the internal sphincter is lifted and divided under direct vision using scissors or diathermy.
*   **Closure:** The skin wound may be closed with absorbable sutures (e.g., Chromic Catgut or Vicryl) or left open to heal by secondary intention.

| Feature | Open Technique | Closed Technique |
| :--- | :--- | :--- |
| **Visualization** | Direct view of muscle fibers | Tactile feel (Blind) |
| **Incision Size** | Larger | Tiny (stab incision) |
| **Bleeding Control** | Easier (diathermy can be used) | Pressure required |
| **Risk of Mucosal Perforation** | Lower | Slightly Higher |
| **Hospital Stay** | Day Case | Day Case |

> [!warning] Diagram Alert
> illustration comparing the Open vs. Closed sphincterotomy techniques, showing the angle of the blade and tissue planes

## Extent of Division
*   The sphincter is divided from the **anal verge** distally.
*   **Proximal Limit:** The cut typically extends to the level of the **apex of the fissure** or the Dentate Line.
*   **Caution:** Excessive division proximally increases the risk of incontinence.

## Post-Operative Management
*   **Analgesia:** Usually minimal; pain relief is often immediate regarding the fissure pain.
*   **Laxatives:** Stool softeners to prevent constipation and straining.
*   **Sitz Baths:** Warm water soaks to aid hygiene and comfort.
*   **Antibiotics:** Generally not required unless specific risks exist.

## Complications
While highly effective (healing rates >90-95%), complications can occur.

| Complication | Description & Management |
| :--- | :--- |
| **Hemorrhage** | Can manifest as external bleeding or a perianal Hematoma. Usually managed with local pressure. |
| **Incontinence** | The most feared complication. Can be minor (flatus/gas incontinence, soilage) or major (loss of control of stool). Occurs in variable rates (approx. 3-10% for minor issues). |
| **Perianal Abscess** | Rare; occurs if infection enters the intersphincteric space. |
| **Fistula-in-Ano** | Can develop if the abscess drains or if the mucosa is breached during surgery. |
| **Recurrence** | Rare (<5%). Usually due to inadequate division of the sphincter. |
| **Keyhole Deformity** | A gutter defect causing soiling, usually from excessive excision of skin/mucosa (more common in fissurectomy than sphincterotomy). |

### Mnemonic for Complications: **"RIPS"**
*   **R**ecurrence
*   **I**ncontinence (Flatus/Feces)
*   **P**ain/Perianal Abscess
*   **S**oiling (Mucus discharge)

## Comparison with Other Procedures
*   **Anal Dilatation (Lord's Procedure):** Uncontrolled manual stretching of the anus. Generally **abandoned** due to high risks of uncontrolled sphincter tearing and incontinence.
*   **Fissurectomy:** Excision of the fissure edges. Often combined with sphincterotomy or [[Botulinum Toxin]] but less effective on its own for reducing pressure.
*   **Anal Advancement Flap:** Used for chronic fissures in patients with low sphincter tone where cutting the muscle is contraindicated (e.g., elderly, previous injury).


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
