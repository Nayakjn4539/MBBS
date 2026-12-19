---
status: pending
tags: []
subject: Pharmacology
topic: Alcohols
up: 563
---

# Drug Deaddiction

### Overview of Alcohol Dependence and Withdrawal

Chronic intake of alcohol leads to both pharmacokinetic tolerance (due to [[Gamma-glutamyl transferase|enzyme induction]]) and pharmacodynamic tolerance (cellular adaptation). Alcohol dependence is clinically defined by the emergence of a withdrawal syndrome that appears hours to days after alcohol consumption is abruptly terminated. 

#### Alcohol Withdrawal Syndrome
Symptoms of alcohol withdrawal include anxiety, sweating, [[tachycardia]], tremor, insomnia, and in severe cases, seizures and [[Barbiturates and Benzodiazepines|delirium tremens]]. 
*   **Primary Treatment:** Long-acting [[benzodiazepines]] such as [[Anticonvulsants#Diazepam|diazepam]] or chlordiazepoxide are the drugs of choice for managing acute withdrawal. They provide a long duration of action and can be gradually tapered off.
*   **Alternative Treatment:** In patients who are refractory to benzodiazepines, phenobarbital, [[dexmedetomidine]], or [[propofol]] may be utilized.

### Alcohol Metabolism

> [!warning] Diagram Alert
> flowchart showing the normal metabolism of ethanol in the liver and the specific enzymatic blockade caused by disulfiram

To understand the pharmacotherapy of deaddiction, it is essential to understand how alcohol is broken down in the body:
1.  [[Effects of Alcohol|Ethanol]] is converted into toxic acetaldehyde by the enzyme alcohol dehydrogenase.
2.  Acetaldehyde is subsequently metabolized into non-toxic acetate by the enzyme aldehyde dehydrogenase.

### FDA-Approved Drugs for Alcohol Deaddiction

*Mnemonic to remember the three FDA-approved drugs for alcohol dependence:*
**DAN** blocks the drink! 
**D**isulfiram, **A**camprosate, **N**altrexone.

#### 1. Disulfiram
*   **Mechanism of Action:** [[Disulfiram]] irreversibly inhibits aldehyde dehydrogenase. If alcohol is consumed, this blockade leads to a rapid accumulation of toxic acetaldehyde.
*   **Clinical Effect:** The accumulation of acetaldehyde causes the highly unpleasant disulfiram-alcohol reaction, which is characterized by flushing, tachycardia, hyperventilation, and nausea. This acts as a strong psychological deterrent to drinking.
*   **Usage:** It is typically prescribed at a dose of 250–500 mg/day. It should only be used in highly motivated patients who are committed to sustained abstinence.
*   **Drug Interactions:** Disulfiram inhibits hepatic [[cytochrome P450]] enzymes, which can dangerously interfere with the metabolism of other drugs such as [[phenytoin]], chlordiazepoxide, [[barbiturates]], and [[Warfarin Sodium|warfarin]].

#### 2. Naltrexone
*   **Mechanism of Action:** [[Naltrexone]] is a pure opioid receptor antagonist with a high affinity for the mu-opioid receptor.
*   **Clinical Effect:** It reduces endogenous opioid activity in the mesolimbic reward pathways, thereby blunting [[Dopamine Precursor - Levodopa|dopamine]] transmission. This diminishes the reinforcing pleasurable effects (euphoria) of alcohol and reduces alcohol craving.
*   **Usage:** It is given orally (typically 50 mg/day) or as a monthly extended-release intramuscular injection to improve compliance. Treatment requires the patient to be completely free of opioids for 7 to 10 days prior to initiation to avoid precipitating opioid withdrawal.
*   **Adverse Effects:** It carries a risk of [[Alcohol Toxicity|hepatotoxicity]] and is contraindicated in patients with elevated aminotransferases (greater than 3 times normal) or frank liver failure.

#### 3. Acamprosate
*   **Mechanism of Action:** Acamprosate acts as a weak NMDA receptor antagonist and possesses modest GABAA receptor agonistic activity. 
*   **Clinical Effect:** It helps maintain abstinence and reduces relapse by normalizing the dysregulated balance between excitatory (glutamate) and inhibitory (GABA) neurotransmission that occurs in chronic alcoholism.
*   **Usage:** It is administered orally (666 mg 2–3 times a day) and is often combined with social and motivational therapy. 
*   **Adverse Effects:** Common side effects include loose stools, diarrhea, nausea, and [[Chronic abdominal pain|abdominal pain]]. 
*   **Contraindications:** It is strictly contraindicated in patients with impaired [[Renal Function Tests|renal function]].

### Non-FDA Approved / Off-Label Drugs

When first-line therapies fail or are contraindicated, several off-label options are utilized in clinical practice:
*   **[[Topiramate]]:** A preferred off-label medication that has been shown to significantly reduce alcohol craving and relapse rates. It is contraindicated in patients with renal stones or [[glaucoma]].
*   **Baclofen:** A GABAB receptor agonist that is sometimes used to reduce relapse, although clinical trial results have been mixed.
*   **[[Gabapentin]]:** An anticonvulsant that can be used off-label for the management of alcohol withdrawal symptoms and dependence.

### Pharmacotherapy Selection Algorithm

> [!warning] Diagram Alert
> treatment algorithm for selecting alcohol deaddiction pharmacotherapy based on patient comorbidities and organ function

The selection of a deaddiction agent heavily depends on evaluating the patient's baseline organ function, specifically targeting the liver and kidneys:
*   **Initial Step:** Perform [[liver function tests]] (LFTs).
*   **Normal to Mildly Elevated LFTs:** Either Naltrexone or Acamprosate can be initiated depending on patient preference and response.
*   **Significant Hepatic Impairment:** If LFTs are >3 times the normal limit or the patient has [[Primary Biliary Cirrhosis|liver cirrhosis]], Acamprosate is the drug of choice because it lacks hepatotoxicity.
*   **Renal Impairment:** If the patient has poor renal function, Acamprosate is absolutely contraindicated. In this scenario, Naltrexone or Topiramate (if no renal stones) should be considered.

### Comparison of Main Deaddiction Agents

| Drug | Primary Mechanism of Action | Major Clinical Effect | Key Contraindications |
| :--- | :--- | :--- | :--- |
| **Disulfiram** | Aldehyde dehydrogenase inhibitor | Causes severe physical reaction to alcohol ingestion | Lack of patient motivation; concomitant use of CYP-metabolized drugs |
| **Naltrexone** | Mu-opioid receptor antagonist | Decreases alcohol reward and craving | Recent opioid use; liver failure |
| **Acamprosate** | NMDA receptor antagonist | Stabilizes glutamate/GABA balance to prevent relapse | Renal impairment |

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
