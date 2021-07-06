class CurrencyDropDown extends React.Component {
  constructor(props) {
    super(props);
    this.state = {
      error: null,
      results: null,
    };
  }

  componentDidMount() {
    // Couldn't get React's request to import without erroring
    var request = new XMLHttpRequest();

    request.open("GET", "/v1/currency/");
    request.setRequestHeader("Accept", "application/json")

    request.onload = () => {
      if (request.status >= 200 && request.status < 400) {
        this.setState({results: JSON.parse(request.responseText)});
      } else {
        this.setState({error: JSON.parse(request.responseText)["error"]});
      }
    };

    request.onerror = () => {
      this.setState({error: "Total implosion"});
    };

    request.send();
  }

  render() {
    const {error, clicked, results, amount} = this.state;

    if (results == null) {
      return "Loading...";
    }

    if (results) {
      var output = React.createElement(
        "select",
        {id: "currency_selector"},
        results.map(function (item) {
          return React.createElement(
            "option", {value: item["id"], key: item["id"]}, item["name"]
          );
        })
      );

      return output;
    }
    else if (error) {
      return error;
    }
  }
}

ReactDOM.render(
  React.createElement(CurrencyDropDown), document.querySelector("#currency")
);
