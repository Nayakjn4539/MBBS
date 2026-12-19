---
status: pending
tags: []
subject: Pharmacology
topic: Antiamoebic Drugs
up: 1210
---

### Sodium Stibogluconate

Sodium stibogluconate (SSG) is a pentavalent antimonial compound primarily used as an antiprotozoal agent for the treatment of [[leishmaniasis]]. Though highly effective historically, its clinical utility in certain geographical regions is currently limited by emerging [[drug resistance]] and significant toxicity. 

---

### Mechanism of Action

Sodium stibogluconate acts as a prodrug and exerts its anti-parasitic effects primarily upon intracellular conversion.

*   **Reduction to Active Form:** Following administration, the pentavalent antimony (Sb⁵⁺) is reduced to the active trivalent antimonial compound (Sb³⁺) by a specific reductase enzyme located within Leishmania amastigotes.
*   **Enzyme Inhibition:** The active trivalent form blocks the glycolytic pathway and fatty acid oxidation pathway in the parasite and inhibits -SH dependent enzymes (sulfhydryl-dependent enzymes).
*   **Oxidative Damage:** The drug promotes the efflux of [[glutathione]] and other reduced thiols from the parasite (which resides within host [[macrophages]]), thereby exposing the amastigotes to lethal oxidative damage. 
*   **Free Radical Generation:** SSG is also believed to increase the production of toxic oxygen free radicals within the parasite, contributing to its eradication.

> [!warning] Diagram Alert
> flowchart showing the mechanism of action of sodium stibogluconate from pentavalent prodrug to trivalent active form, leading to glutathione efflux, oxidative damage, and death of leishmania amastigotes

---

### Pharmacokinetics

| Parameter | Description |
| :--- | :--- |
| **Absorption** | Not absorbed orally; must be administered via **intramuscular injection** (deep into buttocks) or **intravenous injection** (slow IV infusion). |
| **Distribution** | Rapidly absorbed from the injection site and distributed in the extravascular compartment. It accumulates heavily in macrophages of the reticuloendothelial system (spleen and liver), which accounts for its prolonged inhibitory effect on intracellular amastigotes. |
| **Metabolism** | Undergoes minimal host metabolism. |
| **Excretion** | Eliminated rapidly in the urine; roughly 70% of the dose is excreted unchanged within 6 to 12 hours. A small fraction remains stored in tissues for prolonged periods. |

---

### Therapeutic Uses

Sodium stibogluconate is considered a first-line treatment in specific endemic regions (East Africa, Central Asia, South America, and the Mediterranean basin) for the following conditions:

1.  **[[Visceral leishmaniasis]] (Kala-azar):** Administered as a 10 to 20-day course. 
2.  **[[Cutaneous leishmaniasis]]:** Can be given systemically or via intralesional infiltration around the sore.
3.  **Mucocutaneous leishmaniasis**

*Note on Resistance:* Widespread drug resistance has rendered sodium stibogluconate ineffective in certain regions, such as Bihar (India) and Nepal, where over 60% of cases are unresponsive. Alternative therapies like [[miltefosine]], [[Amphotericin|liposomal amphotericin B]], or [[paromomycin]] are preferred in these resistant zones. Resistance mechanisms involve the parasite's reduced capacity to convert the drug to its active trivalent form or alterations in the parasite's thiol metabolism.

---

### Adverse Effects

Sodium stibogluconate has a narrow therapeutic index and is associated with multi-systemic toxicities. Repeated doses have a cumulative toxic effect. 

*   **Cardiovascular:** [[Bradycardia]], Q-T prolongation (which may herald severe [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]]), and occasionally sudden death due to [[shock]]. **Continuous electrocardiogram (ECG) monitoring** is critical during the later days of therapy.
*   **Gastrointestinal:** Nausea, vomiting, [[Epidemiology & control of acute diarrheal disease\|diarrhea]], [[Chronic abdominal pain|abdominal pain]], and a pronounced metallic taste in the mouth.
*   **Hepatic & Pancreatic:** [[Acute Pancreatitis|Pancreatitis]], elevated liver enzymes, and [[jaundice]].
*   **Musculoskeletal:** Myalgia (muscle pain), arthralgia (joint pain), and stiffness of the injected muscle.
*   **Local Reactions:** Injection site pain and the formation of sterile abscesses.
*   **Others:** Headache, skin rashes, [[hematuria]], and mental symptoms.

---

### Mnemonic for Sodium Stibogluconate

To remember the key pharmacological features and side effects, use the mnemonic **STIBO**:

*   **S** – **S**hock / **S**udden death (requires continuous electrocardiogram monitoring for Q-T prolongation)
*   **T** – **T**rivalent active form (acts as a prodrug needing reduction)
*   **I** – **I**ntramuscular or **I**ntravenous administration (poor oral absorption)
*   **B** – **B**locks glycolysis and -SH dependent enzymes
*   **O** – **O**xidative damage (depletes glutathione in amastigotes)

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
