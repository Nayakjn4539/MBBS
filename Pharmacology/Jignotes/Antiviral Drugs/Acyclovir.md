---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1086
---
# Acyclovir

Acyclovir is a prototype antiviral agent and an acyclic guanosine analogue primarily used to treat infections caused by the herpesvirus family. 

#### Mechanism of Action
Acyclovir functions as a prodrug that requires activation via phosphorylation to exert its antiviral effects. 

1. **Initial Phosphorylation:** Acyclovir is converted into acyclovir monophosphate exclusively by viral thymidine kinase. This viral enzyme is vastly more effective at performing this phosphorylation than host cell enzymes, ensuring the drug is predominantly activated only within infected cells.
2. **Subsequent Phosphorylation:** Host cell kinases convert the monophosphate form into the active acyclovir triphosphate.
3. **Target Inhibition:** The active triphosphate form acts as a false substrate and competitively inhibits viral [[DNA polymerase]], leading to termination of the growing viral DNA chain. It is 30 times more potent against the herpes virus enzyme than the mammalian host enzyme. 
4. **Inactivation:** Within the host cells, acyclovir triphosphate is eventually inactivated by cellular phosphatases.

> [!warning] Diagram Alert
> Flowchart demonstrating the step-by-step intracellular phosphorylation of acyclovir by viral thymidine kinase and host cell kinases, culminating in the inhibition of viral DNA polymerase

#### Antimicrobial Spectrum
Clinical use of acyclovir is strictly limited to herpes viruses. The efficacy and sensitivity follow a specific descending order:
* **Most Sensitive:** Herpes simplex virus type 1 (HSV-1) > Herpes simplex virus type 2 (HSV-2).
* **Moderately Sensitive:** [[Varicella-Zoster virus]] (VZV).
* **Least Sensitive/Resistant:** [[Epstein-Barr virus]] (EBV) > [[Cytomegalovirus#Cytomegalovirus|Cytomegalovirus]] (CMV) = Human herpesvirus 6 (HHV-6).

#### Pharmacokinetics (ADME)
| Parameter        | Description                                                                                                                                   |
| :--------------- | :-------------------------------------------------------------------------------------------------------------------------------------------- |
| **Absorption**   | Poor oral bioavailability (~20%). [[Valacyclovir]] (an ester prodrug) is used to overcome this, offering ~70% bioavailability.                |
| **Distribution** | Widely distributed. Crosses the Blood-brain barrier (BBB) to enter the [[cerebrospinal fluid]] (CSF) and heavily concentrates in breast milk. |
| **Metabolism**   | Negligibly metabolized by the liver.                                                                                                          |
| **Excretion**    | Primarily excreted unchanged by the kidneys. Dose reduction is mandatory in patients with renal impairment.                                   |
| **Half-life**    | 2.5 to 3 hours.                                                                                                                               |

#### Clinical Indications and Dosages
* **[[Genital Herpes]]:** Used for both first episodes (200 mg 5 times a day or 400 mg TDS for 10 days) and recurrent cases. Continuous suppressive therapy is advocated for patients with >8 recurrences per year.
* **Mucocutaneous Herpes Simplex:** 10-day oral acyclovir course. In immunocompromised individuals with disseminated lesions, IV acyclovir (15 mg/kg/day for 7 days) is preferred.
* **Herpes Simplex Encephalitis:** Acyclovir is the drug of choice. Must be initiated early via IV (10 to 20 mg/kg every 8 hours for 10 to 21 days) to prevent mortality and neurological sequelae.
* **Herpes Simplex Keratitis:** Administered as an eye ointment (applied 5 times daily) for superficial dendritic or deep stromal ulcers to prevent blindness.
* **[[HSV Infection|Herpes Zoster]] (Shingles):** VZV is less susceptible to acyclovir than HSV, requiring higher doses. Used mostly in severe cases or immunocompromised patients (10 mg/kg/8 hr IV for 7 days) or as high-dose oral therapy (800 mg 5 times daily) if started early.

#### Adverse Effects
Acyclovir is generally well tolerated, but adverse effects depend on the route of administration:
* **Intravenous (IV):** 
  * **Crystalluria and Nephrotoxicity:** Precipitation of acyclovir crystals in renal tubules can cause reversible [[acute kidney injury]]. Prevented by ensuring slow infusion rates and adequate patient hydration.
  * **Neurotoxicity:** Tremors, altered sensorium, hallucinations, and convulsions (rare, usually seen at high doses or in patients with underlying renal dysfunction).
  * Local phlebitis at the injection site.
* **Oral:** Mild gastrointestinal disturbances (nausea, diarrhea), headache.
* **Topical:** Transient burning or stinging sensation upon application. 
* **Pregnancy:** Considered relatively safe and occasionally used to prevent mother-to-child transmission during delivery, though safety data must be weighed against risks. 

#### Mechanism of Resistance
Viral resistance to acyclovir is most commonly isolated from immunocompromised hosts. Resistance mechanisms include:
1. **Deficient or Mutated Thymidine Kinase:** The virus alters or stops producing the enzyme needed to activate the drug (most common).
2. **Altered DNA Polymerase:** Mutated viral polymerase with reduced affinity for the drug.

*Note on Resistance:* Strains resistant via thymidine kinase mutation show cross-resistance to other nucleoside analogues like [[famciclovir]] and valacyclovir. Severe resistant infections (e.g., in AIDS patients) are treated with [[Foscarnet]] or [[Cidofovir]], as these do not require viral kinase activation.

#### 🧠 Mnemonic: ACYCLOVIR
**A**ctive against HSV & VZV
**C**rystalluria (nephrotoxicity with IV formulation)
**Y** (Requires virall**Y** encoded thymidine kinase for activation)
**C**rosses BBB (Drug of choice for Herpes Simplex Encephalitis)
**L**ow oral bioavailability (~20%)
**O**intment, Oral, and IV formulations available
**V**alacyclovir is the prodrug form (better absorption)
**I**nhibits viral DNA polymerase
**R**esistance mainly due to mutated thymidine kinase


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
