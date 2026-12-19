---
status: pending
tags: []
subject: Pharmacology
topic: Uterine Stimulants And Relaxants
up: 322
---

# Ergot Alkaloids-Ergometrine

### [[Ergot Alkaloids]]: Ergometrine (Ergonovine)

#### Source and Chemistry
Ergot is the dried sclerotium of the fungus *Claviceps purpurea*, which naturally grows on the rye plant. Natural ergot alkaloids and their semi-synthetic derivatives, such as ergometrine (also known as ergonovine) and methylergometrine (or methylergonovine), are potent bioactive compounds utilized extensively as uterotonic agents in postpartum women. 

#### Mechanism of Action
The precise mechanism of action of ergometrine on smooth muscle involves complex interactions with multiple receptors.
*   **[[Uterus]]**: The powerful uterotonic action is primarily due to a partial agonistic action on 5-HT2 receptors and alpha-adrenergic receptors. 
*   **[[Central Nervous System]] (CNS)**: It acts as a weak dopaminergic agonist on dopamine D2 receptors in the chemoreceptor trigger zone (CTZ) and on pituitary lactotropes.

> [!warning] Diagram Alert
> Flowchart illustrating the binding of ergometrine to 5-HT2, alpha-adrenergic, and dopamine D2 receptors, leading to uterine contraction and emesis

#### Pharmacological Actions
*   **Uterus**: Ergometrine and methylergometrine significantly increase the force, frequency, and duration of uterine contractions. At lower doses, these contractions are phasic with normal relaxation in between. However, a moderate increase in dose raises the basal tone, and high doses induce sustained uterine contracture. Unlike oxytocin, their stimulant action involves the lower segment of the uterus as well. The gravid uterus exhibits marked sensitivity to these agents, particularly at term and during the early puerperium.
*   **[[Omega-3 Fatty Acid#Cardiovascular System|Cardiovascular System]] (CVS)**: While they are much weaker vasoconstrictors than ergotamine and have a lower propensity to cause endothelial damage, they can still raise [[blood pressure]] and cause general vasoconstriction.
*   **[[Right-Sided Heart Failure#Gastrointestinal Tract|Gastrointestinal Tract]] (GIT)**: High doses have the potential to increase [[peristalsis]].
*   **Central Nervous System (CNS)**: Usual doses do not produce overt CNS effects, but high doses show complex partial agonistic and antagonistic interactions with [[adrenergic receptors]], serotonergic receptors, and dopaminergic receptors in the brain.

#### Pharmacokinetics
| Parameter | Characteristics |
| :--- | :--- |
| **Routes of Administration** | Can be administered orally, intramuscularly (IM), or intravenously (IV). |
| **Onset of Action** | Very rapid; the therapeutic effect can be observed within 10 minutes after intravenous administration. |
| **Duration of Action** | The uterotonic effect lasts for 3 to 6 hours. |

#### Therapeutic Uses
*   **[[Postpartum Hemorrhage]] (PPH)**: The principal clinical indication for ergometrine and methylergometrine is the prophylaxis and treatment of postpartum hemorrhage. Because of their powerful contraction of the myometrium, their use is almost exclusively confined to obstetrics.

#### Contraindications
*   **Pregnancy and Labor**: They are contraindicated in patients during pregnancy and must **never** be used for the initiation of labor. The strong, sustained contractions involve the lower uterine segment, which can cause severe fetal hypoxia, fetal distress, and miscarriage.
*   **[[Atherosclerosis|Cardiovascular Disease]]**: Contraindicated in patients with ischaemic heart disease or angina due to the risk of precipitating coronary vasospasm.
*   **Peripheral Vascular Disease**: Should be avoided because of their intrinsic vasoconstrictor properties.
*   **[[Cardiovascular Diseases|Hypertension]]**: Can exacerbate elevated blood pressure.

#### Adverse Effects
*   **Gastrointestinal/CNS**: Nausea and vomiting are common adverse effects, resulting from the stimulation of dopamine D2 receptors in the chemoreceptor trigger zone. 
*   **Cardiovascular**: May produce vasoconstriction leading to increased blood pressure. Can cause vasospasm of the coronary arteries, resulting in angina.
*   **Other**: Can cause blurred vision and headache.

**Mnemonic to remember contraindications of Ergometrine:**
**CHIP**
*   **C**ardiovascular disease (angina/ischaemic heart disease)
*   **H**ypertension
*   **I**nduction of labor (Causes fetal hypoxia)
*   **P**eripheral vascular disease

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
