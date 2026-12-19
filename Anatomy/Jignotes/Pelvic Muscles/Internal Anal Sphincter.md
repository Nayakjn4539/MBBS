---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Muscles
up: 696
---

# Internal Anal Sphincter

### Gross Anatomy and Extent
The Internal Anal Sphincter is an involuntary sphincter that plays a crucial role in maintaining fecal continence. 
*   **Origin:** It is formed by the thickened inner circular smooth muscle coat of the gut.
*   **Extent:** It surrounds the upper three-fourths (approximately 30 mm) of the [[anal canal]]. 
*   **Boundaries:** It extends from the upper end of the anal canal (anorectal junction) down to the *white line of Hilton*. The distal border of the sphincter corresponds to a palpable depression known as the *intersphincteric groove*.

### Anatomical Relations
*   **Outer Relation:** It is separated from the [[external anal sphincter]] by the *conjoint longitudinal coat* (a fibroelastic layer formed by the fusion of the puborectalis muscle and the outer longitudinal muscle coat of the rectum).
*   **Inner Relation:** Lies deep to the anal mucosa, submucosa, and the internal rectal venous plexus.
*   **Anal Glands:** The intersphincteric space (between the internal and external sphincters) contains anal glands. The ducts of these glands cross the internal anal sphincter to open into the anal sinuses at the level of the anal valves.

> [!warning] Diagram Alert
> Coronal section of the anal canal showing the internal and external anal sphincters, conjoint longitudinal coat, and the intersphincteric groove

### Microanatomy (Histology)
*   **Muscle Type:** Consists entirely of smooth muscle fibers.
*   It is a direct continuation of the thick inner circular layer of the muscularis externa of the rectum.

### Nerve Supply and Actions
The internal anal sphincter is under the involuntary control of the [[autonomic nervous system]]. 

*   **Sympathetic Innervation (L1, L2):** Causes the sphincter to **contract**, keeping the anal canal closed at rest and maintaining continence.
*   **Parasympathetic Innervation (S2, S3, S4 - Pelvic Splanchnic Nerves):** Causes the sphincter to **relax**, allowing for the passage of feces during the act of defecation.

> **Mnemonic for Autonomic Control of the Sphincter:**
> **S**ympathetic = **S**queezes (Contracts)
> **P**arasympathetic = **P**asses (Relaxes)

### Summary of Sphincter Features
| Feature | Description |
| :--- | :--- |
| **Nature of Muscle** | Involuntary, smooth muscle |
| **Derivation** | Thickened inner circular muscle coat of the rectum |
| **Extent** | Upper 3/4th (30 mm) of the anal canal, ending at the white line of Hilton |
| **Innervation** | Autonomic nerves (Sympathetic L1-L2; Parasympathetic S2-S4) |
| **Primary Action** | Maintains resting anal tone; relaxes during defecation |

### Clinical Anatomy
*   **Fecal Incontinence:** Normal continence relies heavily on the resting tone of the internal anal sphincter. Chronic rectal distension with retained feces can trigger a persistent *recto-anal inhibitory reflex*, leading to a chronically relaxed internal anal sphincter and subsequent passive (overflow) fecal leakage.
*   **Anal Fissure:** A rupture or tear of the anal valves (usually due to hard stools) causes an anal fissure. Because the overlying skin is richly supplied by somatic nerves, this condition is extremely painful and is characteristically associated with a marked, painful spasm of the internal anal sphincter.
*   **Fistula-in-Ano and Abscesses:** The anal glands located in the intersphincteric space secrete mucin and open via ducts that pierce the internal anal sphincter. Retrograde passage of bacteria into these glands can cause cryptoglandular infections, leading to intersphincteric abscesses and fistulae that track through the sphincter complex.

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
