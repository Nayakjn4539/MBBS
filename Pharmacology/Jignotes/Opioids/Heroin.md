---
status: pending
tags: []
subject: Pharmacology
topic: Opioids
up: 536
---

# Heroin

### Heroin (Diacetylmorphine)

Heroin, chemically known as diacetylmorphine, is a highly potent, semisynthetic opioid analgesic derived directly from opium through the modification of the [[morphine]] molecule. Although it possesses stronger analgesic properties than morphine, its clinical use is heavily restricted or banned globally (e.g., Schedule I in the US, restricted in India) due to its extreme addiction liability and role as a major illicit drug of abuse.

#### Chemical Properties and Pharmacokinetics
*   **Lipid Solubility:** Heroin is highly lipophilic. This chemical property allows it to cross the Blood-Brain Barrier much more rapidly than morphine.
*   **Prodrug Nature:** Heroin itself binds very poorly to the mu-opioid receptor. It acts as a **prodrug**.
*   **Metabolism:** Once inside the [[central nervous system]], it is rapidly deacetylated into 6-monoacetylmorphine (6-MAM) and subsequently hydrolyzed into morphine. These active metabolites are responsible for the pharmacological effects.
*   **Duration of Action:** The effects wear off quickly, typically lasting only **3 to 5 hours**, causing experienced users to inject multiple times a day (2 to 4 times daily) to avoid withdrawal.

> [!warning] Diagram Alert
> Flowchart depicting the rapid crossing of the blood-brain barrier by highly lipophilic Heroin, followed by its sequential enzymatic deacetylation into 6-MAM and Morphine within the CNS

#### Pharmacological Effects
The clinical and subjective effects of heroin are mediated primarily through the activation of the mu-opioid receptor by its metabolites. 

1.  **Central Nervous System (CNS):**
    *   **Intense Euphoria:** Administered intravenously, it produces a rapid, intense "buzz" or euphoria lasting from 45 seconds to a few minutes.
    *   **Sedation:** The initial rush is followed by a prolonged period of tranquility and [[sedation]], colloquially known as being "on the nod," which lasts up to an hour.
    *   **Analgesia:** Highly effective in reducing pain perception, with greater potency than morphine.
    *   **Respiratory Depression:** A dose-dependent, potentially fatal depression of the medullary respiratory center.
2.  **Ophthalmic:** Causes profound miosis (pinpoint pupils).
3.  **Gastrointestinal:** Decreases motility, leading to severe [[constipation]].

#### Pharmacological Comparison: Heroin vs. Morphine

| Feature | Heroin | Morphine |
| :--- | :--- | :--- |
| **Chemical Name** | Diacetylmorphine | Morphine |
| **Receptor Affinity** | Low (acts as a prodrug) | High (direct agonist) |
| **Lipid Solubility** | Very High | Low to Moderate |
| **Blood-Brain Barrier Penetration** | Rapid | Slower |
| **Analgesic Potency** | Higher | Standard Reference |
| **Addiction Liability** | Extremely High | High |

#### Addiction, Tolerance, and Dependence
Heroin use leads to rapid neurobiological adaptations, causing users to constantly oscillate between a "high" state and the sickness of early withdrawal. 
*   **Tolerance:** Develops rapidly to the euphoric and analgesic effects, necessitating escalating doses. However, tolerance does *not* develop equally to miosis and constipation.
*   **Adulteration Dangers:** Illicit heroin is frequently adulterated (cut) with highly potent synthetic opioids like [[fentanyl]] and carfentanil, making the drug exponentially more lethal and a leading cause of substance use disorder (SUD) deaths.

#### Heroin Withdrawal Syndrome
Abrupt cessation or administration of an opioid antagonist triggers a severe withdrawal syndrome, commonly referred to as going "cold turkey."

**Mnemonic to remember Heroin Withdrawal Symptoms: "WARM TURKEY"**
*   **W**eakness and muscle aches
*   **A**gitation / Dysphoria
*   **R**hinorrhea (runny nose)
*   **M**ydriasis (dilated pupils - opposite of intoxication)
*   **T**ears (Lacrimation)
*   **U**pset stomach (Nausea and vomiting)
*   **R**estlessness and Insomnia
*   **K**icking movements (muscle spasms)
*   **E**levated temperature ([[Fever]] and sweating)
*   **Y**awning

#### Management and Treatment

##### 1. Acute Overdose Management
*   **Primary Antidote:** [[Naloxone]] (administered IV, IM, or intranasally).
*   **Mechanism:** Acts as a rapid, competitive, short-acting opioid receptor antagonist to reverse respiratory depression.
*   *Note:* Because the half-life of naloxone is often shorter than the opioid, repeated doses may be necessary to prevent the patient from relapsing into a coma.

##### 2. Treatment of Heroin Dependence
*   **[[Methadone]]:** A long-acting, synthetic mu-opioid receptor full agonist used for detoxification and maintenance therapy. It blunts withdrawal symptoms and reduces craving.
*   **[[Buprenorphine]]:** A long-acting partial agonist at the mu-opioid receptor. It exhibits a ceiling effect for respiratory depression, making it safer than methadone. Often combined with naloxone to prevent intravenous misuse.
*   **[[Naltrexone]]:** A long-acting competitive opioid antagonist used in maintenance therapy to prevent relapse by blocking the euphoric effects of subsequent heroin use.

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
