---
status: pending
tags: []
subject: Pharmacology
topic: Antiretroviral Drugs
up: 1128
---

# Emtricitabine

### Overview of Emtricitabine (FTC)

Emtricitabine (often abbreviated as FTC) is a potent antiretroviral drug belonging to the class of [[Nucleoside Reverse Transcriptase Inhibitors]] (NRTIs). It is a fluorinated cytidine analogue that is chemically related to [[lamivudine]] (3TC). It demonstrates high efficacy against HIV-1, HIV-2, and the [[Viral Hepatitis B and C\|Hepatitis B Virus]] ([[Hepatitis B|HBV]]).

> [!warning] Diagram Alert
> Flowchart showing the intracellular phosphorylation of emtricitabine into its active triphosphate form and its subsequent binding to the HIV reverse transcriptase enzyme, causing chain termination

### Mechanism of Action
*   **Cellular Entry:** Emtricitabine enters host cells via passive diffusion.
*   **Activation:** Once inside the cell, it is sequentially phosphorylated by host cellular kinases into its active metabolite, emtricitabine 5′-triphosphate.
*   **Inhibition:** The active triphosphate form acts as a competitive inhibitor of the HIV reverse transcriptase enzyme.
*   **Chain Termination:** It gets incorporated into the nascent viral DNA chain. Because it lacks a 3′-hydroxyl group, it prevents the attachment of further nucleotides, leading to premature viral DNA chain termination and halting viral replication.

### Pharmacokinetics (ADME)
Emtricitabine is characterized by a highly favorable pharmacokinetic profile that allows for convenient dosing.

| Pharmacokinetic Parameter | Description |
| :--- | :--- |
| **Absorption** | Rapidly and well-absorbed after oral administration. Bioavailability is high and it can be taken without regard to meals. |
| **Metabolism** | Undergoes very little hepatic metabolism. |
| **Half-life ($t_{1/2}$)** | The plasma half-life is approximately 10 hours. However, the intracellular half-life of the active emtricitabine 5′-triphosphate is much longer (~40 hours), which permits **once-daily (OD) dosing**. |
| **Excretion** | Largely excreted unchanged in the urine by the kidneys. |
| **Dose Adjustment** | Required in patients with renal impairment when creatinine clearance ($CL_{Cr}$) falls below 50 mL/min. |

### Clinical Uses & Therapeutic Indications
Emtricitabine is currently recognized as a first-line agent in global treatment guidelines (including WHO) for the management of HIV.
*   **Treatment of HIV Infection:** Used in combination with other antiretroviral agents for adults, adolescents, children, and infants. It is usually marketed in fixed-dose combination (FDC) tablets to reduce pill burden. 
    *   *Standard Dose:* 200 mg once daily (OD).
    *   *Common Co-formulations:* Combined with tenofovir disoproxil fumarate (TDF) or tenofovir alafenamide (TAF), frequently along with third agents like [[efavirenz]], [[rilpivirine]], [[elvitegravir]]/cobicistat, or [[bictegravir]].
*   **Pre-exposure Prophylaxis ([[HIV  AIDS\|PrEP]]):** FDA-approved in combination with [[tenofovir]] for high-risk adults to prevent the acquisition of [[HIV  AIDS|HIV infection]].
*   *Note:* Although highly active against HBV, it is not typically used as a standalone treatment for Hepatitis B but provides dual coverage in HIV-HBV coinfected patients.

### Adverse Effects
Emtricitabine is widely considered one of the least toxic antiretroviral drugs with an excellent safety profile. 
*   **Common/Mild Effects:** Fatigue, headache, nausea, and [[Epidemiology & control of acute diarrheal disease|diarrhea]].
*   **Dermatological:** Prolonged exposure is uniquely associated with hyperpigmentation of the skin (discoloration), which typically presents as macular lesions on the palms, soles, and sun-exposed areas.
*   **Rebound Hepatitis (Caution):** Because it suppresses HBV, abrupt discontinuation of emtricitabine in HIV-HBV coinfected patients can lead to a severe rebound of HBV replication and a potentially life-threatening exacerbation of hepatitis. 

### Resistance Patterns
*   **M184V/I mutations:** High-level resistance occurs via a single amino acid substitution (mainly M184V or M184I) in the viral reverse transcriptase. This is the same primary mutation that affects lamivudine, conferring cross-resistance between the two drugs.
*   **Clinical quirks of M184V:** Interestingly, the M184V mutation reduces viral fitness. It also restores viral sensitivity to [[zidovudine]] in zidovudine-resistant HIV and partially restores sensitivity to tenofovir in HIV strains harboring the K65R mutation.
*   **K65R mutation:** Confers cross-resistance to emtricitabine, lamivudine, [[abacavir]], and tenofovir.

### 🧠 Mnemonic for Emtricitabine (FTC)
Remember **"FTC"**:
*   **F** - **F**luorinated cytidine analogue
*   **T** - **T**riphosphate is the active form / **T**enofovir's best friend (often co-formulated)
*   **C** - **C**olor changes in skin (hyperpigmentation) / **C**ross-resistance with Lamivudine (3TC)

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
