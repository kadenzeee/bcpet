#include "EventAction.hh"
#include "DecayTimeInfo.hh"

#include "G4Event.hh"
#include "G4Exception.hh"

void EventAction::BeginOfEventAction(const G4Event* event)
{
    auto* mutableEvent = const_cast<G4Event*>(event);

    if (mutableEvent->GetUserInformation() != nullptr) {
        G4Exception(
            "EventAction::BeginOfEventAction",
            "BCPET_EVENT_001",
            FatalException,
            "Event already has user information attached."
        );
        return;
    }

    mutableEvent->SetUserInformation(new DecayTimeInfo());
}
