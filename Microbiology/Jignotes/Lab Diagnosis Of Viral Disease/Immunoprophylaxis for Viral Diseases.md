---
status: pending
tags: []
subject: Microbiology
topic: Lab Diagnosis Of Viral Disease
up: 191
---

# Immunoprophylaxis for Viral Diseases

### Active Immunoprophylaxis (Viral Vaccines)

Active immunoprophylaxis involves the administration of viral antigens to stimulate the host's immune system to produce a specific immune response and immunological memory. Since viral antigens are highly potent immunogens, viral vaccines generally confer prolonged and highly effective immunity.

> [!warning] Diagram Alert
> Flowchart classifying Immunoprophylaxis for Viral Diseases into Active (Live, Killed, Subunit), Passive, and Combined Immunization

#### 1. Live Attenuated Vaccines
These vaccines contain weakened (attenuated) live viruses that multiply within the host, providing continuous antigenic stimulation without causing clinical disease.
*   **Preparation**: Most are prepared by attenuation through **serial passages** in cell cultures or animal hosts. (An exception is the historic smallpox vaccine, which used naturally occurring [[Poxviruses#Vaccinia Virus|vaccinia virus]]).
*   **Advantages**:
    *   Highly immunogenic.
    *   Induces both [[humoral immunity]] and [[Cell Mediated Immunity]].
    *   Provides prolonged, often life-long immunity with a single dose.
    *   Can induce local [[B Cells#Mucosal Immunity|mucosal immunity]] (e.g., secretory IgA) if administered orally or nasally.
*   **Disadvantages**:
    *   Potential risk of reverting to a virulent pathogenic form (e.g., vaccine-associated paralytic poliomyelitis).
    *   Strictly contraindicated in immunocompromised patients and pregnancy.
*   **Examples**:
    *   Measles vaccine
    *   Mumps vaccine
    *   Rubella vaccine
    *   Sabin polio vaccine (Oral Polio Vaccine / OPV)
    *   Yellow fever 17D vaccine
    *   [[Varicella vaccine]]

> **Mnemonic for Live Viral Vaccines:**
> **"ROME Is My Best Place To Yell"** 
> *(Wait, let's keep it strictly for the major viral ones)* -> **"MR. V SYP"**
> **M**easles, **M**umps, **R**ubella, **V**aricella, **S**abin polio, **Y**ellow fever.

#### 2. Killed (Inactivated) Viral Vaccines
These vaccines contain intact but non-infectious viral particles.
*   **Preparation**: Viruses are inactivated using physical or chemical agents such as **heat, phenol, formalin, or beta propiolactone**. 
    *   *Note*: Ultraviolet irradiation is NOT recommended due to the risk of multiplicity reactivation.
*   **Advantages**:
    *   Extremely safe; absolutely no risk of vaccine-associated infection or reversion.
    *   Safe to administer to immunocompromised individuals.
*   **Disadvantages**:
    *   Provides weaker, shorter-lived immune responses.
    *   Requires multiple doses and subsequent booster doses.
    *   Provides little to no Cell Mediated Immunity.
*   **Examples**:
    *   Salk polio vaccine (Injectable Polio Vaccine / IPV)
    *   [[Rabies vaccine]] (e.g., Human diploid cell vaccine)
    *   [[Hepatitis A vaccine]]
    *   Killed influenza vaccine

> **Mnemonic for Killed Viral Vaccines:**
> **"RIP Always"**
> **R**abies, **I**nfluenza, **P**olio (Salk), **A** (Hepatitis A).

#### 3. Subunit / Recombinant Vaccines
Instead of using whole organisms, these vaccines use specific purified antigenic molecules extracted from the pathogen or synthesized in vitro.
*   **Preparation**: Utilizes [[recombinant DNA technology]]. The gene coding for the desired viral antigen is cloned and integrated into the chromosome of a vector (like [[yeast]] or bacteria), which then synthesizes large quantities of the antigen.
*   **Advantages**: Highly safe with no local or systemic infectious side effects.
*   **Examples**:
    *   [[Hepatitis B vaccine]] (contains recombinant hepatitis B surface antigen / [[Hepatitis B|HBsAg]])
    *   Human papillomavirus vaccine (HPV)

---

### Passive Immunoprophylaxis

[[Passive immunoprophylaxis]] involves the direct administration of pre-formed [[Antibody]] (immunoglobulins) to provide immediate, but temporary, protection. 

*   **Indications**: Used for [[Measles containing vaccine#Post-Exposure Prophylaxis|post-exposure prophylaxis]] or in individuals unable to form their own antibodies.
*   **Preparations**: Human immunoglobulins are preferred over animal-derived antisera to avoid hypersensitivity reactions like serum sickness. 
*   **Available human immunoglobulins for viral infections**:
    *   Hepatitis B immunoglobulin (HBIG)
    *   Human rabies immunoglobulin (HRIG)
    *   Varicella-zoster immunoglobulin (VZIG)
    *   Mumps immunoglobulin (historically used, though efficacy is limited)
    *   Measles immunoglobulin

---

### Combined Immunization

This is the simultaneous administration of both a vaccine (for long-term active immunity) and an [[Immunoglobulins|immunoglobulin]] (for immediate passive immunity). 

*   **Rules of Administration**: They must be administered at **different anatomical sites** using separate syringes to prevent the immunoglobulin from neutralizing the live or subunit vaccine antigens.
*   **Clinical Applications**: Highly effective for post-exposure prophylaxis in highly fatal or severe viral diseases.
    *   **[[Rabies]]**: For severe category III animal bites (administering HRIG locally at the wound site + Rabies vaccine intramuscularly).
    *   **Hepatitis B**: For neonates born to HBsAg-positive mothers, or following accidental needlestick injury in unvaccinated healthcare workers.

---

### Comparison Summary Table

| Feature | [[Live Attenuated Vaccines]] | Killed Viral Vaccines |
| :--- | :--- | :--- |
| **Preparation** | Serial passages / Attenuation | Inactivation by formalin, heat, beta propiolactone |
| **Immune Response** | Strong (Humoral + Cellular) | Weaker (Primarily Humoral) |
| **Duration of Immunity**| Long-lasting / Life-long | Short-lived (Requires booster doses) |
| **Risk of Reversion** | Yes | No |
| **Use in Immunocompromised** | Contraindicated | Safe |
| **Examples** | [[OPV]], [[Childhood Immunization Programme\|MMR]], [[Yellow fever vaccine]] | IPV, Rabies vaccine, Hepatitis A vaccine |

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
