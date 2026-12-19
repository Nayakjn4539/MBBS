---
status: pending
tags: []
subject: Community medicine
topic: Epidemiology Of Communicable Diseases
up: 179
---

# Polio end game strategy

### **Polio Eradication and Endgame Strategic Plan (2013-2018)**

The Polio Eradication and Endgame Strategic Plan was developed to simultaneously eradicate both wild poliovirus (WPV) and vaccine-derived poliovirus (VDPV) to achieve a globally polio-free world. 

Because WPV type 2 had not been detected since 1999 (and was officially declared eradicated in September 2015), the continued use of the live type 2 component in the trivalent Oral Polio Vaccine (tOPV) posed an unacceptable risk of causing vaccine-associated paralytic poliomyelitis (VAPP) and circulating vaccine-derived poliovirus (cVDPV). 

#### **The Four Major Objectives (Pillars)**
The endgame strategy rests on four specific time-bound objectives:
1. **Virus detection and interruption:** Detecting and interrupting all poliovirus transmission.
2. **Routine Immunization (RI) strengthening and OPV withdrawal:** Introducing Inactivated Poliovirus Vaccine (IPV) and sequentially withdrawing OPV, starting with the type 2 component.
3. **Containment and certification:** Finalizing long-term containment plans for polioviruses stored in facilities and certifying interruption of transmission.
4. **Legacy planning:** Mainstreaming polio functions, infrastructure, and lessons learned into broader public health initiatives.

> **💡 Mnemonic to remember the 4 Pillars:**
> **D**irty **R**ats **C**an't **L**ick Polio!
> * **D**etect and interrupt the virus
> * **R**outine immunization strengthening & OPV withdrawal
> * **C**ontain and Certify
> * **L**egacy planning

---

#### **Key Interventions in the Endgame Strategy**

**1. Introduction of IPV**
Before the withdrawal of the type 2 component from OPV, it was mandatory to introduce at least 1 dose of IPV into routine immunization systems globally. 
* *Rationale:* This mitigates the risk of a type 2 polio outbreak by priming the population's immunity against type 2 poliovirus. 
* *In India:* IPV was integrated into the National Immunization Schedule on **30th November 2015**.

**2. The "Switch" (tOPV to bOPV)**
This was a globally synchronized cessation of trivalent OPV (containing types 1, 2, and 3) and replacement with bivalent OPV (containing only types 1 and 3). 
* Manufacturers entirely halted the supply of tOPV to ensure type 2 was permanently removed from immunization programs.
* **National Switch Date (India):** 25th April 2016.
* **National Validation Day (India):** 9th May 2016 (Confirmation that all remaining tOPV stocks were destroyed).

**3. Fractional Dose IPV (fIPV)**
Due to global IPV shortages and cost factors, India adopted a fractional dose of IPV as an alternative to the full intramuscular dose. Studies proved that two fractional doses provide higher immunogenicity than a single standard dose.

| **Parameter** | **Standard IPV** | **Fractional IPV (fIPV)** |
| :--- | :--- | :--- |
| **Dose** | 0.5 mL | 0.1 mL |
| **Route** | Intramuscular (IM) | Intradermal (ID) |
| **Site of administration** | Anterolateral thigh | Right Upper arm |
| **Schedule in India** | 1 dose at 14 weeks | 2 doses: at 6 weeks and 14 weeks |
| **Syringe used** | 0.5 mL Auto-Disable (AD) syringe | 0.1 mL Auto-Disable (AD) syringe |

---

#### **Clinical Relevance**
Globally, about **97% of cVDPV cases** and **40% of VAPP cases** were caused exclusively by the type 2 Sabin virus strain present in tOPV. Clinically, VAPP and wild poliovirus infections present with indistinguishable descending asymmetric flaccid paralysis. Eradicating WPV2 while still administering live OPV2 meant perfectly healthy children were developing paralysis strictly from the vaccine. *The Switch* halted this iatrogenic risk while IPV maintained the necessary humoral immunity against type 2.

> [!warning] Diagram Alert
> Flowchart depicting the Polio Endgame Strategy timeline: Routine Immunization Strengthening -> IPV Introduction (Nov 2015) -> The Switch from tOPV to bOPV (April 2016) -> Complete OPV withdrawal -> Containment & Final Polio-free certification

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
