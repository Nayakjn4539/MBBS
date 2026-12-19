---
status: pending
tags: []
subject: Biochemistry
topic: Heavy Metal Poisoning
up: 703
---
# Mercury Poisoning

Mercury poisoning is a severe form of heavy metal toxicity resulting from exposure to various forms of mercury. As the most common industrial poison, mercury exhibits distinct toxicological profiles depending on its chemical state: elemental mercury, inorganic mercury, or organic mercury. 

#### Forms of Mercury and Common Origins
*   **Elemental Mercury:** Exposure typically occurs via inhalation of mercury vapor from broken thermometers, sphygmomanometers, or dental amalgam.
*   **Inorganic Mercury:** Found in calomel (cathartic), topical medicines, and materials used in the plastic industry.
*   **Organic Mercury (Methyl mercury):** Often originates from paints, fungicides, and cosmetics. In the environment, marine bacteria synthesize methyl mercury ($CH_3-Hg^+$) from mercury salt wastes. This highly lipid-soluble form bioaccumulates in fish, making the consumption of contaminated fish the most common cause of organic mercury poisoning.

> [!warning] Diagram Alert
> Flowchart illustrating the biomagnification of methyl mercury from industrial waste through marine bacteria into fish, leading to human ingestion and Minamata disease

#### Clinical Manifestations

The toxic effects of [[mercury]] depend heavily on the type of exposure and whether it is an acute or chronic event.

| Form of Mercury | Acute Toxicity Features | Chronic Toxicity Features |
| :--- | :--- | :--- |
| **Elemental Mercury** | [[Hemodynamic Pulmonary Edema\|Pulmonary edema]], Encephalopathy. | **Erethism** (see detailed triad below). |
| **Inorganic Mercury** | [[Gingivitis]], [[Gastritis]], Vomiting, Pulmonary edema. | Erethism, prominent neuropsychiatric manifestations, [[Acute renal failure\|Renal failure]] (due to deposition of mercuric salts). |
| **Organic Mercury** | *(Usually presents with chronic progressive symptoms)* | **Minamata disease** triad (see below), Toxic encephalopathy, Sensory neuropathy, [[Intention tremor]], [[Hearing loss]], Spasticity. |

##### Classical Triads in Mercury Poisoning

**1. Erethism (Seen in Elemental and Inorganic Mercury Poisoning)**
A classical triad of symptoms characterizing chronic exposure:
*   **Oral lesions:** Gingivitis, excessive salivation, and stomatitis.
*   **Tremor**
*   **Psychological changes:** Insomnia, shyness, emotional instability, and memory loss.
> **Mnemonic for Erethism Triad:** **TOP**
> **T**remor
> **O**ral lesions
> **P**sychological changes

**2. Minamata Disease (Seen in Organic Mercury Poisoning)**
First identified during an epidemic in Minamata Bay, Japan (1953–1960) due to industrial methyl mercury effluent. Since organic mercury easily crosses the Blood-Brain Barrier and placenta, it causes devastating neurological damage. The classical triad includes:
*   **Dysarthria**
*   **Ataxia**
*   **Visual field constriction**
> **Mnemonic for Minamata Triad:** **DAV**
> **D**ysarthria
> **A**taxia
> **V**isual field constriction

#### Laboratory Investigations

*   **Blood Mercury Levels:** 
    *   Normal level: $< 1 \text{ mg/dL}$.
    *   Toxicity symptoms appear: $2 \text{ to } 5 \text{ mg/dL}$.
    *   Fatal level: $15 \text{ mg/dL}$.
*   **[[Routine urine analysis|Urine Analysis]]:** Elevated urinary excretion of mercury is strongly indicative of chronic poisoning.
*   **Hair Analysis:** Extremely useful for detecting and quantifying past exposure to organic mercury compounds.

#### Treatment and Management

The primary pharmacological intervention involves the use of specific [[chelating agents]] that bind to the heavy metal, preventing it from damaging the sulfhydryl (-SH) groups of essential enzymes and facilitating its excretion:
*   **[[Dimercaprol]] (BAL - British Anti-Lewisite):** Initially developed as a detoxifying agent for chemical warfare, it effectively chelates mercury, pulling the metal ions from enzyme combinations so they can be excreted in the urine.
*   **[[D-penicillamine]]:** Increases the renal excretion of mercury.
*   **N-acetylcysteine:** Used to help increase the excretion and reduce the toxicity of mercury. 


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
