---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 407
---

### Live Attenuated Vaccines

**Concept and Definition**
* A vaccine is an immunobiological preparation that provides specific protection against a given infectious disease.
* Live attenuated vaccines consist of living organisms that have been artificially weakened (attenuated) so that they lose their virulence or clinical pathogenicity while retaining their immunogenicity. 
* Because the microbes remain viable, they multiply within the host, providing continuous and prolonged antigenic stimulation.
* Due to this replication, the resulting antigenic dose within the body becomes much larger than the dose that was initially administered.

**Immunological Response**
* Live vaccines closely mimic the natural infection, presenting the immune system with all major and minor immunogenic components of the organism.
* They elicit a robust, highly effective, and long-lasting immune response, often yielding prolonged (sometimes lifelong) immunity.
* **[[Cell Mediated Immunity]]**: Unlike killed vaccines, live attenuated vaccines are highly effective at inducing a strong T cell response.
* **Mucosal immunity**: They are uniquely capable of stimulating the production of local secretory IgA antibodies at mucosal surfaces (especially when administered orally or intranasally), acting as a primary barrier to microbial entry.

> [!warning] Diagram Alert
> flowchart showing the administration of a live attenuated vaccine its replication in host tissues and the subsequent activation of both humoral and cell mediated immune pathways

**Characteristics: Live vs. Killed Vaccines**
| Feature | Live Vaccine | Killed Vaccine |
| :--- | :--- | :--- |
| **Number of doses** | Single (Exception: [[Poliomyelitis\|Oral polio vaccine]] requires multiple spaced doses) | Multiple doses required |
| **Need for adjuvant** | No | Yes |
| **Duration of immunity** | Longer (years to life) | Shorter |
| **Effectiveness of protection** | Greater | Lower |
| **Mucosal immunity (IgA)** | Induced | Absent |
| **Cell Mediated Immunity** | Induced | Poor |
| **Stability at room temperature** | Low (fragile, requires cold chain) | High |
| **Reversion to virulent form** | Possible (e.g., vaccine-associated poliomyelitis) | No |
| **Excretion and transmission to non-immune contacts** | Possible | No |

**Examples of Live Attenuated Vaccines**

*Mnemonic to remember important Live Vaccines: "**R**ome **I**s **M**y **B**est **P**lace **T**o **Y**ell & **C**ry"*
* **R**otavirus
* **I**nfluenza (intranasal live attenuated form)
* **M**easles and **M**umps (part of the MMR vaccine)
* **B**CG vaccine (derived from Mycobacterium bovis to protect against [[tuberculosis]])
* **P**olio (Oral polio vaccine / Sabin vaccine)
* **T**yphoid (live oral Ty21a strain)
* **Y**ellow fever (17D vaccine strain)
* **C**hickenpox (Varicella zoster virus vaccine)
* *Other notable live vaccines include:* Epidemic typhus vaccine, Adenovirus vaccine (oral formulation used in military recruits), and Smallpox vaccine ([[Poxviruses#Vaccinia Virus|Vaccinia virus]]).

**Contraindications and Precautions**
* **[[Acquired Immunodeficiency Syndrome|Immunodeficiency]]**: Live vaccines are strictly contraindicated in individuals with compromised immunity due to underlying conditions like [[leukemia]], [[lymphoma]], or other [[Xeroderma Pigmentosum#Malignancies|malignancies]].
* **Immunosuppressive Therapy**: Patients taking [[Topical and Systemic Corticosteroids|corticosteroids]] or other immunosuppressive drugs must not receive live vaccines. In such hosts, the attenuated strain can replicate unchecked, resulting in a severe, disseminated infection.
* **Pregnancy**: Live vaccines are generally unsafe and contraindicated in pregnant women because of the potential risk to the [[Human Chorionic Gonadotropin|fetus]]. They should only be administered if the risk of acquiring the natural infection vastly exceeds the theoretical risk of fetal harm.
* **Dosing Intervals**: If a patient requires two different live vaccines, they should either be given simultaneously or separated by a minimum interval of at least 4 weeks to prevent viral interference. (*Exception: The [[Yellow fever vaccine]] can be administered less than 4 weeks after the MMR vaccine*).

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
