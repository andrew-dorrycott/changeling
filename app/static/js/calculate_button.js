class CalculateButton extends React.Component {
  constructor(props) {
    super(props);
    this.state = {
      clicked: false,
      error: null,
      results: null,
      amount: null,
    };
  }

  exchange() {
    // Couldn't get React's request to import without erroring
    var request = new XMLHttpRequest();

    request.open("POST", "/v1/exchange");
    request.setRequestHeader("Accept", "application/json")
    request.setRequestHeader("Content-Type", "application/json")

    request.onload = () => {
      if (request.status >= 200 && request.status < 400) {
        this.state.results = JSON.parse(request.responseText);
      } else {
        this.state.error = "Something broke";
      }
      this.setState({ clicked: false });
    };

    request.onerror = () => {
      this.state.error = "Total implosion";
      this.setState({ clicked: false });
    };

    request.send('{"amount":1.91,"currency":1}');
  }

  render() {
    const { error, clicked, results, amount } = this.state;

    if (results) {
      var output = "For " + amount + ", you get the following coin:"
      for (var key in results) {
        output = output + "<br\>" + results[key] + "x " + key;
      }
      ReactDOM.render(output, document.querySelector("#results"));
    }

    var button_message = "Get Coin";
    if (clicked) {
      return "Calculating...";
    }
    else if (error) {
      button_message = "Errored: Try Again";
    }

    return React.createElement(
      "button",
      {
          onClick: () => {
            this.setState({ clicked: true });
            this.exchange();
          }
      },
      button_message
    );
  }
}

ReactDOM.render(
  React.createElement(CalculateButton), document.querySelector("#calculate")
);
