---
status: pending
tags: []
subject: Physiology
topic: Motility Of Large Intestine
up: 694
---

# Defecation Reflex

The defecation reflex is a combined involuntary (spinal) and voluntary reflex that coordinates the evacuation of feces from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. 

#### Initiation and Sensory Thresholds
*   **Trigger:** [[Mass peristalsis]] propels fecal matter into the rectum, which is normally empty.
*   **Receptor Activation:** Distension of the rectal wall stimulates local stretch receptors.
*   **Pressure Thresholds:** 
    *   **First urge to defecate:** Occurs when the rectal pressure reaches approximately **18 mm Hg**.
    *   **Involuntary defecation:** Occurs when the rectal pressure reaches or exceeds **55 mm Hg**, overriding voluntary control.

#### Neural Pathways of Defecation
The reflex involves a highly coordinated interplay between the [[enteric nervous system]], the [[autonomic nervous system]], and the somatic nervous system.

1.  **Afferent Pathway:** Signals from rectal stretch receptors travel via afferent nerve fibers to the sacral segments of the spinal cord (S2, S3, S4).
2.  **Efferent Parasympathetic Pathway (Involuntary):** 
    *   Motor impulses travel via parasympathetic nerve fibers in the pelvic nerves.
    *   **Action:** Causes powerful rhythmic contractions of the descending colon, sigmoid colon, and rectum.
    *   **Internal Sphincter:** Concurrently causes relaxation of the internal anal sphincter (smooth muscle). This relaxation is mediated by inhibitory neurotransmitters, specifically vasoactive intestinal polypeptide (VIP) and [[nitric oxide]] (NO).
3.  **Efferent Somatic Pathway (Voluntary):**
    *   Motor impulses travel via somatic nerve fibers in the pudendal nerve.
    *   **Action:** Maintains tonic contraction or allows voluntary relaxation of the external anal sphincter (striated muscle).

> [!warning] Diagram Alert
> flowchart showing the neural pathway and sequence of events in the defecation reflex from rectal distension to sphincter relaxation

#### The Anal Sampling Mechanism
When the internal anal sphincter relaxes due to rectal filling, a small amount of content enters the upper anal canal. This initiates the **anal sampling mechanism**, where heavily innervated sensory mucosa distinguishes whether the rectal contents are solid, liquid, or gaseous in nature.

#### Sequence of Events

**Scenario A: Defecation is Convenient**
*   **Voluntary Relaxation:** The cerebral cortex sends inhibitory signals to the pudendal nerve, causing the external anal sphincter to relax.
*   **Associated Motor Actions:**
    *   **[[Valsalva maneuver]]:** Taking a deep breath, closure of the glottis, and contraction of the abdominal wall muscles severely increases intra-abdominal pressure to assist in expulsion.
    *   **Pelvic Floor Descent:** The pelvic floor muscles relax downward and pull outward on the anal ring, straightening the anorectal angle to evaginate the feces.

**Scenario B: Defecation is Inconvenient**
*   **Voluntary Contraction:** The external anal sphincter is forcefully contracted via the pudendal nerve to prevent stool loss.
*   **Receptive relaxation / Accommodation:** The rectum accommodates to its new volume (stress relaxation).
*   **Sphincter Reset:** The internal anal sphincter contracts again, and the external anal sphincter eventually relaxes as the initial urge temporarily subsides until the next mass peristalsis wave occurs. 

#### Sphincter Tone Maintenance
At rest, maintaining continence depends on both sphincters:
*   **Internal anal sphincter:** Contributes **70% to 80%** of resting anal tone.
*   **External anal sphincter:** Contributes **20% to 30%** of resting anal tone.

> **Mnemonic:** 
> To remember the spinal roots responsible for both the parasympathetic erection of the reflex and the somatic pudendal control:
> *"**S2, S3, S4** keeps the poop off the floor!"* 

#### Clinical Correlates
*   **[[Hirschsprung disease]] (Congenital Megacolon):** Failure of the enteric nervous system (specifically the myenteric plexus) to develop in a distal segment of the colon. This segment remains permanently contracted, blocking the passage of feces and preventing the normal defecation reflex.
*   **[[Spinal shock]] / Transection:** Following spinal cord injury above the sacral level, voluntary control of the external anal sphincter is lost. Once spinal shock passes, the intrinsic spinal defecation reflex returns, leading to involuntary automatic emptying (neurogenic bowel) whenever the rectum fills.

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
