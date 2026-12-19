---
status: pending
tags: []
subject: Pharmacology
topic: Antihelminthic Drugs
up: 1217
---
# Pyrantel Pamoate

**Overview and Clinical Indications**
Pyrantel pamoate is a broad-spectrum antihelminthic drug primarily utilized for the treatment of various nematode infections. It is highly effective and clinically indicated for the eradication of the following intestinal parasites:
*   **Roundworm** (*Ascaris lumbricoides*)
*   **[[Hookworm Infection|Hookworm]]** (*Ancylostoma duodenale*, *Necator americanus*)
*   **Pinworm** (*Enterobius vermicularis*)

**Mechanism of Action**
The therapeutic efficacy of pyrantel pamoate relies on disabling the parasite's motor function, allowing the host to clear the infection naturally:
*   It functions primarily as a depolarizing neuromuscular blocker (depolarizing NMB) specifically targeting the parasite.
*   It simultaneously causes a decrease or inhibition in the cholinesterase enzyme within the parasite.
*   The combination of intense depolarizing blockade and cholinesterase inhibition leads to severe paralysis of the organism. 
*   Because the worms are paralyzed and unable to anchor to the intestinal wall, the host safely expels the paralyzed worms via normal gastrointestinal motility.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of action of pyrantel pamoate acting as a depolarizing neuromuscular blocker and cholinesterase inhibitor leading to worm paralysis and expulsion

**Clinical Administration**
*   **Targeted Pinworm Therapy:** When treating a pinworm infection, the standard dose of pyrantel pamoate must be repeated after 2 weeks. This protocol is required to kill any newly hatched parasites that matured from eggs surviving the initial treatment, ensuring complete expulsion of paralyzed worms.

**Important Drug Interactions**
Careful attention must be paid to concurrent antihelminthic therapies due to opposing mechanisms of action.

| Interacting Drug | Pharmacodynamic Conflict | Clinical Recommendation |
| :--- | :--- | :--- |
| **Piperazine citrate** | Piperazine citrate acts as a GABA receptor agonist which induces *flaccid paralysis* in worms. This directly antagonizes the *depolarizing* (spastic) neuromuscular blockade induced by pyrantel pamoate. | **Avoid co-administration.** These drugs oppose each other's therapeutic actions. |

**Mnemonic**
To easily remember the specific parasites targeted by this drug, think of **"Pyrantel's PHaRm"**:
*   **P** - Pinworm
*   **H** - Hookworm
*   **R** - Roundworm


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
